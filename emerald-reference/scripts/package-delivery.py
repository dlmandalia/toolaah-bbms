from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
root=Path.cwd()
out=root.parent/'BBDM-Emerald-Reference-Complete.zip'
with ZipFile(out,'w',ZIP_DEFLATED,compresslevel=5,strict_timestamps=False) as z:
 for p in root.rglob('*'):
  if not p.is_file(): continue
  rel=p.relative_to(root)
  if any(x in {'node_modules','.git','dist','pdf-qa','screen-qa'} for x in rel.parts): continue
  if rel.parts[0]=='public' and len(rel.parts)>1 and rel.parts[1] in {'handoff','evidence','reports'}: continue
  z.write(p,'emerald-reference/'+rel.as_posix())
print(str(out))
print(out.stat().st_size)

