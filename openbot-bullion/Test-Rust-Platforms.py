"""Run the same scored cases on the three installed native engines, offline from WhatsApp."""
import json
import os
import re
import runpy
import subprocess
import tempfile
import uuid
from pathlib import Path
from datetime import datetime, timezone, timedelta

root=Path(__file__).resolve().parent
m=runpy.run_path(str(root/"Train-History.py"))
labels=json.loads((root/"booking-replay-labels.json").read_text())
routes=json.loads((Path(os.environ["LOCALAPPDATA"])/"BullionOpenBot/whatsapp/routes.json").read_text(encoding="utf-8-sig"))
rows=m["messages"](m["PRIVATE"]/"export-1.zip",True)[2]
flags=m["historical_flags"]()
items=[]
for i,(dt,sender,text) in enumerate(rows,1):
    known=flags.get(("LKS Bullion",dt.strftime("%Y-%m-%d %H:%M"),text.strip()),set())
    event=dict(id=str(i),chat="demo-booking",sender=sender,text=text,booking_date=dt.date().isoformat(),
               edited=bool(known & {"is_edit","is_delete"}) or "<This message was edited>" in text,
               media=bool(re.search(r"<Media omitted>|\(file attached\)",text,re.I)),quoted="is_reply" in known)
    items.append(dict(event=event,thread="bullion-archive",at=int(dt.replace(tzinfo=timezone(timedelta(hours=5,minutes=30))).timestamp()),trusted_reply=sender=="Dipen Mandalia"))
fixtures=[]
for group in ["positive","negative","gold-negative","purchase-negative","purchase-positive"]:
    for case in json.loads(m["archived"]("fast-path-tests.zip",group+".json")):
        event=dict(id=case["id"],chat="demo-booking",sender="tester",text=case["text"],
                   booking_date=(case.get("timestamp") or "2026-11-21")[:10],
                   quoted=bool(case.get("is_reply")),edited=bool(case.get("is_edit")),media=bool(case.get("has_media")))
        fixtures.append((dict(event=event,thread="fixture-"+case["id"],at=1),group,case.get("expect",{})))

def call(cmd,data):
    p=subprocess.run(cmd,input=data.encode(),capture_output=True,timeout=90)
    if p.returncode:raise RuntimeError(p.stderr.decode(errors="replace")[:240])
    return p.stdout.decode()

def persisted_event(ordinal):
    item=items[ordinal-1]
    history=[]
    for h in items[max(0,ordinal-5):ordinal-1]:
        e=h["event"]
        history.append(dict(text="" if e["edited"] or e["media"] else e["text"],
                            sender=e["sender"],thread=h["thread"],at=h["at"],trusted_reply=h["trusted_reply"]))
    return item["event"]|dict(evidence=dict(thread=item["thread"],at=item["at"],history=history))

for name,route in routes.items():
    exe=route[:-2]
    batch=items+[f[0] for f in fixtures]
    result=[json.loads(line) for line in call(exe+["classify-stream"],"".join(json.dumps(x)+"\n" for x in batch)).splitlines()]
    assert len(result)==len(batch)
    unresolved=[]
    for serial,i,j,party,qty,premium,price,fixed,delivery in labels:
        r=result[i-1]
        output=r.get("bookings",[r])[j]
        ref=(party,qty,premium,price,fixed,delivery,"silver",rows[i-1][0].date().isoformat(),qty-fixed)
        actual=tuple(output.get(k) for k in ["party","peti","signed_premium","mcx"])+(output.get("fixed_peti",0),output.get("delivery_day"),output.get("metal"),output.get("booking_date"),output.get("pending_peti",output.get("peti")))
        if output["status"]!="demo_booked" or actual!=ref:unresolved.append(serial)
    assert unresolved==[151,157],(name,unresolved)
    assert [i for i,r in enumerate(result[:len(items)],1) if i>=706 and r["status"]=="demo_booked"]==sorted({r[1] for r in labels if r[0]!=151})
    for (_,category,ex),r in zip(fixtures,result[len(items):]):
        assert (r["status"]=="demo_booked")==(category=="positive"),(name,category,r)
        if category=="positive":
            for k,v in [("kind","kind"),("peti","peti"),("party","partySheetName"),("signed_premium","premium"),("mcx","mcx"),("delivery_day","deliveryDay"),("gst_inclusive_price","gstInclusiveX")]:
                assert r.get(k)==ex.get(v),(name,k,v)
    with tempfile.TemporaryDirectory() as tmp:
        db="/tmp/bullion-test-"+uuid.uuid4().hex+".db" if name=="Rakazo" else str(Path(tmp)/"trial.db")
        for ordinal in [730,811,832,903]:
            data=json.dumps(persisted_event(ordinal))
            receipt=json.loads(call(exe+["process",db],data))
            assert receipt==result[ordinal-1],(name,ordinal,receipt)
        assert json.loads(call(exe+["process",db],data))==dict(status="duplicate",original=receipt)
        for key in ("wrong_sender","stale","wrong_thread","untrusted"):
            e=persisted_event(903);e["id"]=key
            if key=="wrong_sender":e["sender"]="other sender"
            if key=="stale":e["evidence"]["at"]+=3600
            if key=="wrong_thread":e["evidence"]["thread"]="other chat"
            if key=="untrusted":e["evidence"]["history"][-1]["trusted_reply"]=False
            assert json.loads(call(exe+["process",db],json.dumps(e)))["status"]=="review",key
    print(f"{name}: 16/18 historical sales, 52/52 fixtures, persisted batch/partial/context, duplicate and four invalid contexts passed.",flush=True)
