from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
r=Path('emerald-reference/evidence');s=Image.open('design-exploration/assets/emerald-treasury-unified-sage.png').convert('RGB')
for name,box in [('phone',(8,154,264,789)),('ipad',(277,154,751,789)),('laptop',(764,154,1529,789))]:
 crop=s.crop(box);crop.save(r/(name+'-source.png'));a=Image.open(r/('round4-'+name+'.png')).convert('RGB');w=min(a.width,900);crop=ImageOps.contain(crop,(w,2000));a=ImageOps.contain(a,(w,2000));sheet=Image.new('RGB',(w*2,max(crop.height,a.height)+30),'#ddd');sheet.paste(crop,(0,30));sheet.paste(a,(w,30));ImageDraw.Draw(sheet).text((10,8),'SELECTED SOURCE / CURRENT NORMAL PRODUCT VIEW',fill='#111');sheet.save(r/('round4-comparison-'+name+'.png'))

