# Standalone PDF mirrors verified screen contract data, not the rejected handoff.
from pathlib import Path
import json,re
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont("ArialUnicode", "C:/Windows/Fonts/arial.ttf"))
R=Path(__file__).resolve().parents[1]; O=R/'handoff'; specs=json.loads((O/'screen-contracts.json').read_text('utf-8')); styles=getSampleStyleSheet();
for st in styles.byName.values(): st.fontName='ArialUnicode'
styles['BodyText'].fontSize=9;styles['BodyText'].leading=12;styles['Title'].textColor=colors.HexColor('#063d2c'); story=[]
def p(t,style='BodyText'):story.append(Paragraph(escape(str(t).replace("◪", "Decision:")).replace('\n','<br/>'),styles[style]));story.append(Spacer(1,7))
p('BBDM · Emerald Treasury','Title');p('Designer handoff · 23-screen implementation contract','Heading1')
p('Authority: selected Emerald Treasury generated board. Compressed app images are visual references, not native screenshot exports. Only Gold Ledger has detailed accepted screen anatomy; sixteen supporting screens are design-system extensions. No user visual acceptance or pixel-identity claim.')
p('Verification: default route components were server-rendered. Source attributes establish controls and labels, not completed browser interactions or durable storage. The HTML companion contains source snapshots, icon mappings, CSS and JSON links. Business contracts inherited from earlier work are requirements to reconcile, not automatic evidence of implementation.')
p('Design system','Heading2');p('Deep emerald/forest header; warm ivory canvas; sage booking headers; fine green outlines; brushed gold selected controls; platinum Silver segments; red destructive actions. Georgia serif titles and locally bundled Inter 400/600/700 body; frozen source records the exact final cascade. Phosphor regular SVG icons. Numeric rows use tabular numerals. Desktop breakpoint >=1100px; iPad 600–1099px; phone <=599px; app max-width1600px.')
p('Owner decisions and operational rules','Heading2');p((O/'LATEST-DECISIONS.md').read_text(encoding='utf-8-sig'));p('Open evidence: G01/G02 formula and rounding, G04 approved document templates, G05 bar identity, G06 credential scopes/expiry/rotation, G07 backup/restore. Additional accountant and settlement decisions remain where explicitly flagged. No claim that all business requirements are known.')
for s in specs:
 story.append(PageBreak());p(s['id']+' · '+s['title'],'Heading1');p(s['businessPurpose']);p(s['visualAuthority']);p('Fixed anatomy','Heading2');p(json.dumps(s['fixedAnatomy'],ensure_ascii=False));p('Every field: deterministic design treatment','Heading2')
 for f in s['fieldDesignTreatments']:p(f['label'],'Heading3');p('; '.join(str(k)+': '+str(v) for k,v in f.items() if k!='label'))
 p('Every action: deterministic design treatment','Heading2')
 for a in s['actionDesignTreatments']:p(a['label'],'Heading3');p('; '.join(str(k)+': '+str(v) for k,v in a.items() if k!='label'))
 p('Designed states','Heading2');p(json.dumps(s['designedStates'],ensure_ascii=False));p('Verified default controls','Heading2')
 for a in s['defaultControls']:p(a['element']+': '+a['attributes'])
 p('Associated labels: '+' · '.join(s['sourceLabels']));p('Verified default actions','Heading2')
 for a in s['defaultActions']:p(a['label']+' | '+a['attributes'])
 p('Responsive adaptations','Heading2')
 for k,v in s['responsive'].items():p(k+': '+v)
 p('State verification boundaries','Heading2')
 for k,v in s['statePolicy'].items():p(k+': '+v)
 p('Requirements to reconcile — inherited business contract','Heading2');p(s['requirementProvenance'])
 for cat,items in s['requirementsToReconcile'].items():
  p(cat,'Heading3')
  if isinstance(items,list):
   for item in items:p('; '.join(str(k)+': '+str(v) for k,v in item.items()) if isinstance(item,dict) else item)
  else:p(json.dumps(items,ensure_ascii=False))
def footer(c,d):c.setFont('Helvetica',8);c.drawString(38,25,'BBDM Emerald · implementation evidence and unresolved requirements');c.drawRightString(556,25,str(d.page))
SimpleDocTemplate(str(O/'BBDM-Emerald-Design-Handoff.pdf'),leftMargin=38,rightMargin=38,topMargin=38,bottomMargin=42).build(story,onFirstPage=footer,onLaterPages=footer)
print('PDF generated:',O/'BBDM-Emerald-Design-Handoff.pdf')


