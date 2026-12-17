from pathlib import Path
p=Path('src/SupportScreens.jsx')
s=p.read_text(encoding='utf-8-sig');a=s.index(" if(screen==='SCR-21')");b=s.index(" if(screen==='SCR-22')",a)
s=s[:a]+" if(screen==='SCR-21')return <Contacts notify={notify}/>;\n"+s[b:]
s=s.replace("import React,{useState}","import Contacts from './Contacts';\nimport React,{useState}")
p.write_text(s,encoding='utf-8')
