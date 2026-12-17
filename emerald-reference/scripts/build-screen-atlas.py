from pathlib import Path
import json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image
R=Path(__file__).resolve().parents[1];O=R/'handoff';specs=json.loads((O/'screen-contracts.json').read_text('utf-8')); W,H=landscape(A3)
missing=[str(R/'evidence'/f'final-{d}-{s["id"]}.png') for s in specs for d in ['phone','ipad','laptop'] if not (R/'evidence'/f'final-{d}-{s["id"]}.png').exists()]
if missing:raise SystemExit('Atlas waiting for '+str(len(missing))+' final screenshots')
c=canvas.Canvas(str(O/'BBDM-Emerald-Responsive-Screen-Atlas.pdf'),pagesize=(W,H));c.setTitle('BBDM Emerald —23-screen responsive atlas')
for s in specs:
 c.setFillColorRGB(.024,.24,.17);c.rect(0,0,W,H,fill=1,stroke=0);c.setFillColorRGB(1,.98,.93);c.setFont('Helvetica-Bold',22);c.drawString(28,H-38,s['id']+' | '+s['title']);c.setFont('Helvetica',10);c.drawString(28,H-57,'Actual normal product captures. Gold Ledger is the selected screen reference; other screens are design-system extensions.')
 columns=[(28,240,'phone','390 CSS px'),(288,355,'ipad','834 CSS px'),(663,W-691,'laptop','1440 CSS px')]
 for x,w,device,label in columns:
  c.setFillColorRGB(1,.98,.93);c.setFont('Helvetica-Bold',12);c.drawString(x,H-82,label)
  f=R/'evidence'/f'final-{device}-{s["id"]}.png';img=Image.open(f);iw,ih=img.size;scale=min(w/iw,(H-135)/ih);dw,dh=iw*scale,ih*scale;c.drawImage(ImageReader(img),x,H-96-dh,width=dw,height=dh)
 c.setFillColorRGB(1,.98,.93);c.setFont('Helvetica',9);c.drawString(28,22,'Full-page default captures; fixed nav may appear at viewport boundary within long images. Raw PNG links retain native detail; contracts cover conditional states.');c.showPage()
c.save();print('23-page responsive atlas built')

