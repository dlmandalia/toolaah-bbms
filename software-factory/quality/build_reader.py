"""Generate an offline reading copy from the Markdown source documents."""
from pathlib import Path
import re, html

root=Path(__file__).resolve().parents[1]
def inline(s):
 s=html.escape(s)
 s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
 s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
 s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:'<a href="'+m[2]+'">'+m[1]+'</a>',s)
 return s
def render(text):
 out=[];code=[];fence=False;table=False
 for line in text.splitlines():
  if line.startswith('```'):
   if fence: out.append('<pre><code>'+html.escape('\n'.join(code))+'</code></pre>');code=[]
   fence=not fence;continue
  if fence:code.append(line);continue
  if line.startswith('|'):
   if re.match(r'^\|[\s:|\-]+\|\s*$',line):continue
   if not table:out.append('<div class="table"><table>');table=True
   out.append('<tr>'+''.join('<td>'+inline(c.strip())+'</td>' for c in line.strip().strip('|').split('|'))+'</tr>');continue
  if table:out.append('</table></div>');table=False
  if not line.strip():continue
  h=re.match(r'^(#{1,6})\s+(.*)',line)
  if h:level=len(h[1]);out.append(f'<h{level}>'+inline(h[2])+f'</h{level}>')
  elif re.match(r'^[-*] ',line):out.append('<p class="bullet">• '+inline(line[2:])+'</p>')
  else:out.append('<p>'+inline(line)+'</p>')
 if table:out.append('</table></div>')
 return '\n'.join(out)
files=[root/'README.md']+sorted(root.glob('[0-9][0-9]-*.md'))
nav=[];sections=[]
for i,f in enumerate(files):
 title=next((x.lstrip('# ') for x in f.read_text(encoding='utf-8').splitlines() if x.startswith('# ')),f.stem)
 nav.append(f'<a href="#doc-{i}">{html.escape(f.stem)}</a>')
 sections.append(f'<article id="doc-{i}"><p class="source">Editable source <a href="{f.name}">{f.name}</a></p>'+render(f.read_text(encoding='utf-8'))+'</article>')
style='''body{margin:0;background:#f4f6fa;color:#15283a;font:16px/1.65 system-ui,Arial}aside{position:fixed;width:245px;inset:0 auto 0 0;background:#142c3b;padding:24px;overflow:auto;color:white}aside a{display:block;color:#dceaf3;text-decoration:none;padding:7px 0;font-size:13px}aside strong{font-size:23px}main{margin-left:293px;padding:32px;max-width:1180px}article{background:white;padding:38px;margin-bottom:32px;border:1px solid #d7e1e7;scroll-margin-top:20px}h1{font-size:30px;line-height:1.3}h2{margin-top:32px;font-size:23px}h3{margin-top:26px}p{margin:12px 0}a{color:#15665e}code{font-size:13px;background:#eef2f5;padding:2px 4px}pre{background:#edf2f5;padding:18px;overflow:auto;font-size:12px;white-space:pre-wrap}pre code{padding:0}.table{overflow:auto}table{border-collapse:collapse;width:100%;font-size:13px}td{padding:10px;border:1px solid #d7e1e7;vertical-align:top}tr:first-child{background:#e9eff4;font-weight:600}.source{font-size:12px;color:#607581}.bullet{padding-left:16px}header{padding:16px 0 28px}header h1{margin-bottom:4px}.links{display:flex;gap:12px;flex-wrap:wrap}.links a{padding:8px 14px;background:white;border:1px solid #cad6dc;text-decoration:none;border-radius:4px}@media(max-width:780px){aside{position:static;width:auto;padding:18px}aside nav{display:flex;gap:14px;overflow:auto}aside a{white-space:nowrap}main{margin:0;padding:16px}article{padding:20px}h1{font-size:25px}}@media print{aside,header{display:none}main{margin:0;padding:0}article{border:0;padding:0;break-before:page}pre{font-size:9px}.table{overflow:visible}}'''
page='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bullion software factory handoff</title><style>'+style+'</style><aside><strong>Bullion project</strong><p>Software factory handoff</p><nav>'+''.join(nav)+'</nav></aside><main><header><h1>Build from one shared specification</h1><p>Business requirements, product decisions, screen designs and technical contracts · 7 November 2026</p><div class="links"><a href="design/emerald-reference/handoff/index.html">Selected Emerald design</a><a href="deployment/WINDOWS-SERVER-HANDOFF.md">Windows deployment</a><a href="contracts/openapi.json">API contract</a><a href="contracts/schema.sql">Database reference</a><a href="quality/FINAL-HANDOFF-VERIFICATION.md">Final handoff verification</a></div><p class="source">Specification package and design demonstration. Production software has not been implemented. Markdown sources remain authoritative. Diagrams are retained as readable Mermaid definitions.</p></header>'+''.join(sections)+'</main></html>'
(root/'index.html').write_text(page,encoding='utf-8')
combined='\n\n---\n\n'.join(f.read_text(encoding='utf-8') for f in files if f.name!='README.md')
(root/'COMPLETE-SPECIFICATION.md').write_text(combined,encoding='utf-8')
labels=['Earlier dashboard','Earlier inline view','Earlier booking detail','Earlier pending rate detail','Overview','Today','Gold Ledger','Silver Ledger','Delivery Dashboard','Reference Rate Pending','Received and Due']
gallery='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Original mockup references</title><style>body{font:16px/1.6 system-ui;margin:24px auto;max-width:1400px;padding:16px;background:#f4f6fa;color:#15283a}img{width:100%;height:auto;border:1px solid #cad6dc}figure{margin:32px 0}a{color:#15665e}</style><h1>Original mockup references</h1><p>Recovered source images, preserved unchanged. Their figures and older MCX labels do not override current requirements.</p><a href="../index.html">Back to package</a>'+''.join(f'<figure><figcaption><h2>{i} {label}</h2></figcaption><img loading="lazy" src="original-mockups/asset-{i}.png" alt="Original {html.escape(label)} mockup"></figure>' for i,label in enumerate(labels,1))+'</html>'
(root/'references/index.html').write_text(gallery,encoding='utf-8')
print(f'Generated offline reader and combined specification from {len(files)} documents')
