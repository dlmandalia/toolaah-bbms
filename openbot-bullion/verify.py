"""Verify the Windows binaries, real database state, restoration and replay safety."""
from pathlib import Path
import concurrent.futures as cf,json,sqlite3,subprocess,tempfile,time,statistics
base=Path(__file__).resolve().parent
bin=base/'bin/bullion-demo.exe'
with tempfile.TemporaryDirectory() as t:
 db=Path(t)/'test.db'
 def call(event):
  res=subprocess.run([bin,'process',db],input=json.dumps(event),capture_output=True,text=True,check=True)
  return json.loads(res.stdout)
 e=dict(chat='demo-booking',id='1',sender='tester',text='2 peti -1100 demo metals')
 start=time.perf_counter();assert call(e)['status']=='demo_booked';first_ms=round((time.perf_counter()-start)*1000,1)
 with cf.ThreadPoolExecutor(6) as p:assert all(v['status']=='duplicate' for v in p.map(call,[e]*12))
 assert call(dict(e,text='3 peti -1100 demo metals'))['reason']=='id_conflict'
 assert call(dict(e,id='2',text='purchase 1 peti'))['reason']=='supplier_purchase'
 assert call(dict(e,id='3',chat='real'))['status']=='ignored'
 assert call(dict(e,id='4',text='packing list'))['owner']=='Guha'
 assert call(dict(e,id='5',quoted=True))['status']=='review'
 assert call(dict(e,id='6',edited=True))['status']=='review'
 snap=list(db.with_suffix('.snapshots').glob('*.db'));assert len(snap)==1
 def count(path):
  from contextlib import closing
  with closing(sqlite3.connect(path)) as con:return con.execute('select count(*) from events').fetchone()[0]
 assert count(snap[0])==0
 dest=Path(t)/'backup.db';subprocess.run([bin,'backup',db,dest],check=True,capture_output=True)
 assert count(db)==count(dest)==5
 for i,(msg,expected) in enumerate([('1 peti demo metals-3900','demo_booked'),('1 peti -3200 demo metals and 1 peti -3300 dm test','review'),('supplier packing list 2 bars','review'),('MCX 152038 demo metals','review'),('-2500','review'),('1','review')]):
  assert call(dict(e,id=f'fresh-{i}',text=msg))['status']==expected
 # Reopen the backup in a new process. Its booking must remain idempotent.
 assert json.loads(subprocess.run([bin,'process',dest],input=json.dumps(e),capture_output=True,text=True,check=True).stdout)['status']=='duplicate'
 print('PASS: native executable, concurrent duplicate suppression, edited and quoted messages, review routes, backup and restore. First local booking including process start and snapshot:',first_ms,'ms')

