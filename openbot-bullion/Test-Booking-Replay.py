"""Score initial sale instructions against reported booking fields, after the replay finishes."""
from datetime import datetime, timedelta
import runpy
from pathlib import Path
import json
from silver_replay import SilverReplay

m=runpy.run_path(str(Path(__file__).with_name("Train-History.py")))
file=m["PRIVATE"]/"export-1.zip"
rows=m["messages"](file,True)[2]
pred=m["sequence_replay"](file)
# serial, message ordinal, line, canonical party, peti, signed premium, MCX, fixed peti, delivery
labels=json.loads(Path(__file__).with_name("booking-replay-labels.json").read_text())
assert len({(r[1],r[2]) for r in labels})==18
passed=[];review=[]
for serial,i,idx,party,qty,premium,rate,fixed,delivery in labels:
    events=pred.get(i,[])
    if len(events)<=idx:review.append(serial);continue
    o=events[idx]
    got=(o["party"],o["peti"],o["signed_premium"],o.get("mcx"),o.get("fixed_peti",0),o.get("delivery_day"))
    if (got==(party,qty,premium,rate,fixed,delivery) and o["booking_date"]==rows[i-1][0].date().isoformat()
        and o["metal"]=="silver" and o.get("pending_peti",qty-fixed)==qty-fixed):
        passed.append(serial)
    else:review.append(serial)
assert review==[151,157],(passed,review)
assert not (set(i for i in pred if i>=706)-{x[1] for x in labels})
def new():
    return SilverReplay(m["FORMS"],m["classify"],"Dipen Mandalia")
for name in ("positive","negative","gold-negative","purchase-negative","purchase-positive"):
    for c in json.loads(m["archived"]("fast-path-tests.zip",name+".json")):
        dt=datetime.fromisoformat(c["timestamp"]) if c.get("timestamp") else datetime(2026,1,1)
        result=new().feed(1,dt,"tester",c["text"],bool(c.get("is_edit") or c.get("has_media")),bool(c.get("is_reply")))
        assert len(result)==int(name=="positive"),(name,c["id"],result)
        for o in result:
            ex=c["expect"]
            for k,v in {"peti":"peti","kind":"kind","party":"partySheetName","signed_premium":"premium","mcx":"mcx","delivery_day":"deliveryDay","gst_inclusive_price":"gstInclusiveX"}.items():
                assert o.get(k)==ex.get(v),(c["id"],k)
for text in ("1 peti Nakoda -3000\n1 peti mystery -1234","2 peti Nakoda -3000\n3 peti MCX rate 150000",
             "5 peti MCX price 150000","1","1 peti Nakoda -3000\nSo total 2 peti"):
    assert not new().resolve("tester",datetime.now(),text),text
for variant in ("clean","wrong sender","expired","wrong price","interrupted"):
    stream=new()
    for i in range(899,904):
        d,s,t=rows[i-1]
        if i==903:
            if variant=="wrong sender":s="another member"
            if variant=="expired":d+=timedelta(hours=1)
            if variant=="interrupted":stream.feed(0,d,"another member","another open request")
        if variant=="wrong price" and i==902:t=t.replace("152038","152039")
        out=stream.feed(i,d,s,t)
    assert bool(out)==(variant=="clean"),variant
print("Pass:",passed,"Review:",review)
print("52 historical fixtures passed; invalid, stale, interrupted and cross-sender context checks passed.")
