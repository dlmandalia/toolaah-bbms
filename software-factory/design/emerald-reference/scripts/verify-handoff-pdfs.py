from pathlib import Path
import json
import pypdfium2 as pdf
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1];O=R/'handoff';Q=O/'pdf-qa';Q.mkdir(exist_ok=True)
report=[]
for name in ['BBDM-Emerald-Design-Handoff.pdf','BBDM-Emerald-Responsive-Screen-Atlas.pdf']:
 f=O/name
 if not f.exists():continue
 d=pdf.PdfDocument(str(f));tiles=[];textchars=0
 for i in range(len(d)):
  page=d[i];img=page.render(scale=.38).to_pil().convert('RGB');img.thumbnail((220,310));tile=Image.new('RGB',(240,340),'#e2e5db');tile.paste(img,((240-img.width)//2,20));ImageDraw.Draw(tile).text((10,322),str(i+1),fill='black');tiles.append(tile);textchars+=page.get_textpage().count_chars()
 for j in range(0,len(tiles),20):
  sheet=Image.new('RGB',(240*4,340*5),'#e2e5db')
  for k,t in enumerate(tiles[j:j+20]):sheet.paste(t,((k%4)*240,(k//4)*340))
  sheet.save(Q/(name.replace('.pdf','')+'-contact-'+str(j//20+1)+'.jpg'),quality=88)
 report.append({'file':name,'pages':len(d),'allPagesRendered':True,'textCharacters':textchars,'contactSheets':(len(d)+19)//20,'scope':'Every page rasterized successfully; contact sheets support structural visual inspection. No claim of every-word proofreading.'})
(Q/'render-report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
