"""Chronological silver-sale replay. Evidence from the current sale's confirmation is unavailable."""
import re
from datetime import timedelta

# Curated links, enabled only after both pieces of earlier chat evidence have appeared.
LINKS = [
    ("om bullion", "OM BULLION AGRA", "1 peti mcx price 155193 om bullion", "1 peti @ ₹1,55,193/kg"),
    ("grow more bullion", "GROW MORE BULLION", "1 peti grow more bullion -3800 153902", "serial 134: grow more bullion,"),
    ("usha jwels", "USHA JEWELLERS", "1 peti -250 usha jwels", "104 — usha jewellers:"),
    ("ananat bullion", "ANANT BULLION", "1 peti ananat bullion -3050", "151 — anant bullion: 1 peti / 30 kg booked"),
]
DAY = r"(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)"


class SilverReplay:
    def __init__(self, forms, classify, responder):
        self.forms = {key:set(names) for key,names in forms.items()}
        self.classify = classify
        self.responder = responder
        self.pending_links = {}
        self.history = []
        self.outputs = {}
        self.compile_aliases()

    def compile_aliases(self):
        self.alias = re.compile(r"(?<!\w)(?:"+"|".join(map(re.escape,sorted(self.forms,key=len,reverse=True)))+r")(?!\w)",re.I)

    def sale(self, text, date):
        found=list(self.alias.finditer(text))
        if len(found)!=1 or len(self.forms[found[0][0].casefold()])!=1: return None
        party=next(iter(self.forms[found[0][0].casefold()]))
        if re.search(r"\b(?:demo metals|dm test)\b",text,re.I): return None
        m=found[0]
        norm=(text[:m.start()]+"demo metals"+text[m.end():]).lower().strip()
        delivery=re.search(rf" ({DAY}) ({DAY})$",norm)
        if delivery: norm=norm[:delivery.start()]
        fix=re.search(r"\s+(?:(\d+) peti\s+)?mcx (?:rate|price) (\d{5,6})$",norm)
        if fix: norm=norm[:fix.start()]
        else: norm=re.sub(r" mcx pending$","",norm)
        norm=re.sub(r"^(\d+\s+peti)\s+silver\s+",r"\1 ",norm)
        norm=re.sub(r"(?<!\S)([+-])\s+(\d+)\b",r"\1\2",norm)
        result=self.classify(norm,date,False,False,False)
        if result["status"]!="demo_booked": return None
        result=dict(result,party=party)
        if fix:
            qty=int(fix[1]) if fix[1] else result["peti"]
            rate=int(fix[2])
            if not 0<qty<=result["peti"] or not 50000<=rate<=500000 or result["kind"]!="PREMIUM": return None
            result.update(kind="PREMIUM_MCX" if qty==result["peti"] else "PARTIAL_MCX",
                          mcx=rate,fixed_peti=qty,pending_peti=result["peti"]-qty)
        if delivery:
            if result.get("delivery_day"): return None
            result["delivery_day"]="/".join(d.title() for d in delivery.groups())
        return result

    def resolve(self, sender, dt, text):
        date=dt.date().isoformat()
        lines=[l.strip() for l in text.splitlines() if l.strip()]
        if len(lines)>1:
            parts=[self.sale(l,date) for l in lines]
            if all(parts): return parts
        # An additional lot plus a total: require the previous order and its explicit receipt.
        total=re.fullmatch(r"(.+?)\s+so total (\d+) peti",text,re.I|re.S)
        if total and len(self.history)>=2:
            prev,receipt=self.history[-2:]
            item=self.sale(total[1],date)
            old=self.sale(prev[2],date)
            if (item and old and old==item and prev[1]==sender and receipt[1]==self.responder
                and dt-prev[0]<=timedelta(hours=1) and int(total[2])==old["peti"]+item["peti"]
                and re.match(r"\d+ — "+re.escape(old["party"])+r": "+str(old["peti"])+r" peti /",receipt[2],re.I)
                and "booked" in receipt[2].lower() and "verified in silver booking" in receipt[2].lower()
                and re.search(r"Premium:\s*"+re.escape(format(old["signed_premium"],",").replace("-","−₹"))+r"/kg",receipt[2],re.I)):
                return [item]
        # A bare integer is a quantity only in a fully bound clarification.
        if re.fullmatch(r"[1-9]\d?",text) and len(self.history)>=4:
            opener,q1,answer,q2=self.history[-4:]
            if (opener[1]==answer[1]==sender and q1[1]==q2[1]==self.responder and sender!=self.responder
                and dt-opener[0]<=timedelta(minutes=10)):
                a=re.fullmatch(r"(\d{5,6}) (.+?) mcx rate",opener[2],re.I)
                b=re.fullmatch(r"❓ (.+?) has no booking pending MCX in Silver Booking \(all fixed\)\. Is MCX (\d+) for a new booking\? Please send peti and premium\.",q1[2],re.I)
                c=re.fullmatch(r"❓ Noted premium ([+-]\d+) for (.+?), MCX (\d+)\. How many peti\?",q2[2],re.I)
                if (a and b and c and a[1]==b[2]==c[3] and answer[2]==c[1] and
                    self.forms.get(a[2].casefold())==self.forms.get(b[1].casefold())==self.forms.get(c[2].casefold()) and self.forms.get(a[2].casefold())):
                    item=self.sale(f"{text} peti {a[2]} {c[1]} mcx rate {a[1]}",date)
                    if item:return [item]
        item=self.sale(text,date)
        return [item] if item else []

    def feed(self,ordinal,dt,sender,text,blocked=False,quoted=False):
        if self.history and dt<self.history[-1][0]:raise ValueError("out-of-order chat")
        sale=self.resolve(sender,dt,text) if not (blocked or quoted) else []
        if sale:self.outputs[ordinal]=sale
        lower=text.strip().casefold()
        for alias,party,request,reply in LINKS:
            if lower==request and not blocked:self.pending_links[alias]=(dt,sender)
            evidence=self.pending_links.get(alias)
            if (evidence and not blocked and sender==self.responder and sender!=evidence[1]
                and dt-evidence[0]<=timedelta(hours=2) and reply in lower and party.casefold() in lower):
                self.forms.setdefault(alias,set()).add(party)
                self.forms.setdefault(party.casefold(),set()).add(party)
                self.compile_aliases()
        self.history.append((dt,sender,text if not blocked else ""))
        self.history=self.history[-4:]
        return sale
