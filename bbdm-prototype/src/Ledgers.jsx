import React, { useState } from 'react';
import { Icon, Button, Badge, Search, Stat, money } from './common';

const kg = n => `${n.toFixed(3)} kg`;
const goldSales = [
  {name:'PRITAM BULLION',qty:10,done:2,total:145098466.8,rows:[{id:'G-1024',date:'29 Oct 2026',qty:3,done:0,premium:-1150,rate:143275},{id:'G-1025',date:'30 Oct 2026',qty:7,done:2,premium:-1150,rate:141681}]},
  {name:'DMR',qty:6,done:0,total:86796000,rows:[{id:'G-1026',date:'31 Oct 2026',qty:3,done:0,premium:-1150,rate:145810},{id:'G-1027',date:'02 Nov 2026',qty:3,done:0,premium:-1150,rate:145810}]},
  {name:'ANANT BULLION',qty:2,done:0,total:28706200,rows:[{id:'G-1028',date:'03 Nov 2026',qty:1,done:0,premium:-1000,rate:144531},{id:'G-1029',date:'04 Nov 2026',qty:1,done:0,premium:-1000,rate:144531}]},
];
const goldBuys = [
  {name:'MANDALIA METALS',qty:3,done:1,total:43260000,rows:[{id:'P-0801',date:'06 Nov 2026',qty:1,done:1,premium:-1000,rate:145000},{id:'P-0802',date:'06 Nov 2026',qty:2,done:0,premium:-1000,rate:145300}]},
  {name:'CITY BULLION',qty:2,done:0,total:28840000,rows:[{id:'P-0803',date:'06 Nov 2026',qty:2,done:0,premium:-1000,rate:145200}]},
];
const silverSales = [
  {name:'CHINTAMANI',qty:150,done:0,actual:0,total:26876850,rows:[{id:'S-2105',date:'30 Oct 2026',qty:30,done:0,premium:-2700,rate:185100},{id:'S-2106',date:'03 Nov 2026',qty:30,done:0,premium:-1500,rate:null},{id:'S-2107',date:'03 Nov 2026',qty:30,done:0,premium:-1500,rate:null},{id:'S-2108',date:'04 Nov 2026',qty:30,done:0,premium:-2000,rate:182500},{id:'S-2109',date:'05 Nov 2026',qty:30,done:0,premium:-2000,rate:182500}]},
  {name:'NAKODA',qty:60,done:0,actual:0,total:10704450,rows:[{id:'S-2110',date:'05 Nov 2026',qty:30,done:0,premium:-1500,rate:180000},{id:'S-2111',date:'06 Nov 2026',qty:30,done:0,premium:-1500,rate:180000}]},
  {name:'MOON STAR',qty:60,done:0,actual:0,total:10692600,rows:[{id:'S-2112',date:'06 Nov 2026',qty:30,done:0,premium:-2000,rate:180210},{id:'S-2113',date:'06 Nov 2026',qty:30,done:0,premium:-2000,rate:180210}]},
];
const silverBuys = [
  {name:'SILVER HOUSE',qty:120,done:60,actual:59.8,total:21600000,rows:[{id:'SP-0701',date:'06 Nov 2026',qty:60,done:60,premium:-2000,rate:181500},{id:'SP-0702',date:'06 Nov 2026',qty:60,done:0,premium:-2000,rate:182500}]},
  {name:'METAL SUPPLIERS',qty:30,done:0,actual:0,total:5400000,rows:[{id:'SP-0703',date:'06 Nov 2026',qty:30,done:0,premium:-2000,rate:182000}]},
];

export function Ledger({metal='Gold',onBook,onDelivery,notify}) {
  const silver = metal.toLowerCase() === 'silver';
  const [removed,setRemoved]=useState({qty:0,done:0,pendingRate:0});
  const adjust=(r,direction)=>setRemoved(x=>({qty:x.qty+direction*r.qty,done:x.done+direction*r.done,pendingRate:x.pendingRate+direction*(r.rate?0:r.qty)}));
  return <div key={metal}>
    <div className="ledger-heading"><h1 className="screen-title"><Icon name={silver?'silver':'gold'}/>{metal} Ledger — Sales & Purchases</h1><div className={`stats ${silver?'cols-2':'cols-3'}`}>
      {silver ? <><Stat label="Open Silver (Trade Book)" value={`${(360-removed.qty)/30} Peti / ${(360-removed.qty).toFixed(3)} kg`} metal="silver"/><Stat label="MCX Pending" value={`${(60-removed.pendingRate).toFixed(3)} kg`} metal="silver"/></> : <><Stat label="Booked Gold" value={kg(20.5-removed.qty)} metal="gold"/><Stat label="Delivered Gold" value={kg(2-removed.done)} metal="gold"/><Stat label="Pending Gold" value={kg(18.5-removed.qty+removed.done)} metal="gold"/></>}
    </div></div>
    <LedgerSection key={`${metal}-sales`} metal={metal} silver={silver} onAdjust={adjust} initial={silver?silverSales:goldSales} onBook={onBook} onDelivery={onDelivery} notify={notify}/>
    <LedgerSection key={`${metal}-buys`} metal={metal} silver={silver} purchase initial={silver?silverBuys:goldBuys} onBook={onBook} onDelivery={onDelivery} notify={notify}/>
  </div>;
}
function LedgerSection({metal,silver,purchase=false,initial,onBook,onDelivery,notify,onAdjust}) {
 const [parties,setParties]=useState(()=>structuredClone(initial));
 const [expanded,setExpanded]=useState({[initial[0].name]:true});
 const [search,setSearch]=useState('');
 const [all,setAll]=useState(false);
 const [selected,setSelected]=useState({[initial[0].rows[0].id]:true});
 const [receipt,setReceipt]=useState(purchase?`${initial[0].name}|${initial[0].rows.at(-1).id}`:null);
 const [qty,setQty]=useState(silver?'60.000':'2.000');
 const [actual,setActual]=useState('59.800');
 const [bar,setBar]=useState('S00701');
 const [edit,setEdit]=useState(null);
 const [premium,setPremium]=useState('');
 const [error,setError]=useState('');
 const [deleted,setDeleted]=useState(null);
 function deleteEntry(p,r){
  setDeleted({parties:structuredClone(parties),row:r});
  const weight=y=>y.qty*(y.rate?y.rate+y.premium:0);
  const totalWeight=p.rows.reduce((sum,y)=>sum+weight(y),0);
  setParties(ps=>ps.map(x=>x.name===p.name?{...x,qty:x.qty-r.qty,done:x.done-r.done,actual:(x.actual||0)*(x.done?(x.done-r.done)/x.done:1),total:totalWeight?x.total*(1-weight(r)/totalWeight):x.total,rows:x.rows.filter(y=>y.id!==r.id)}:x).filter(x=>x.rows.length));
  if(edit===r.id)setEdit(null);
  if(receipt===`${p.name}|${r.id}`)setReceipt(null);
  if(!purchase)onAdjust?.(r,1);
  notify?.(`Deleted booking ${r.id}. Undo is available in the ledger.`);
 }
 function undoDelete(){setParties(deleted.parties);if(!purchase)onAdjust?.(deleted.row,-1);setDeleted(null);notify?.('Booking restored.');}

 const filtered=parties.filter(p=>`${p.name} ${p.rows.map(r=>r.id).join(' ')} ${bar}`.toLowerCase().includes(search.toLowerCase()));
 function saveReceipt(p,r){
  const value=Number(qty); if(!Number.isFinite(value)||value<=0||value>r.qty-r.done){setError(`Enter a quantity greater than zero and up to ${kg(r.qty-r.done)}.`);return;}
  if(silver&&(!bar.trim()||!Number(actual)||Number(actual)<=0)){setError('Enter the actual weight and bar number.');return;}
  setParties(ps=>ps.map(x=>x.name===p.name?{...x,done:x.done+value,actual:(x.actual||0)+(silver?Number(actual):value),rows:x.rows.map(y=>y.id===r.id?{...y,done:y.done+value}:y)}:x));
  setReceipt(null);setError('');notify?.(`Receipt saved for ${p.name} — ${kg(value)}`);
 }
 function toggleReceipt(p,r){setReceipt(`${p.name}|${r.id}`);setQty((r.qty-r.done).toFixed(3));setError('');}
 const header = purchase ? (silver?['Supplier','Bookings','Purchased Peti','Purchased KG','Received Qty','Actual Weight','Pending Receipt KG','Net Rate /kg','Final Payable']:['Supplier','Bookings','Purchased KG','Received KG','Pending Receipt KG','Delivery Qty','Net Rate /10g','Final Payable','Actions']) : (silver?['Party','Bookings','Booked Peti','Booked KG','Delivered Qty','Actual Weight','Pending KG','Net Rate /kg','Final Receivable']:['Party','Bookings','Booked KG','Delivered KG','Pending KG','Delivery Qty','Net Rate /10g','Final Receivable','Actions']);
 return <section className="section ledger-section">
  {deleted&&<div className="deletion-notice" role="status">Booking {deleted.row.id} deleted.<Button onClick={undoDelete}>Undo delete</Button><Button aria-label="Dismiss deletion notice" onClick={()=>setDeleted(null)}><Icon name="close" size={16}/></Button></div>}
  <div className={`section-bar ${purchase?'purchase':''}`}><h2>{metal} {purchase?'Purchases — Supplier-wise':'Sales — Customer-wise'}</h2>{silver&&<span className="muted">Booked KG = Peti × 30 • Record actual {purchase?'received':'delivered'} weight separately</span>}{!silver&&<><Search value={search} onChange={setSearch} placeholder={`Search ${purchase?'supplier':'customer'}...`}/><Button variant="primary" onClick={()=>onBook?.(metal,purchase?'Purchase':'Sale')}><Icon name="plus"/>Add {metal} {purchase?'Purchase':'Sale'}</Button></>}</div>
  {silver&&<div className="toolbar"><div className="segmented"><button className={!all?'active':''} onClick={()=>setAll(false)}>Aggregated {purchase?'Supplier':'Customer'}-wise</button><button className={all?'active':''} onClick={()=>setAll(true)}>All Entries</button></div><Search value={search} onChange={setSearch} placeholder={`Search ${purchase?'supplier':'customer'}, booking no. or bar number...`}/><Button variant="primary" onClick={()=>onBook?.(metal,purchase?'Purchase':'Sale')}><Icon name="plus"/>Add {metal} {purchase?'Purchase':'Sale'}</Button></div>}
  <div className="table-wrap"><table className="data-table"><thead><tr>{header.map(h=><th key={h}>{h}</th>)}</tr></thead><tbody>
   {filtered.map(p=><React.Fragment key={p.name}><tr className="party-row"><td><button className="tree-toggle" aria-expanded={!!expanded[p.name]||all} onClick={()=>setExpanded(x=>({...x,[p.name]:!x[p.name]}))}><span className={expanded[p.name]||all?'chevron-open':''}><Icon name="chevron" size={16}/></span><strong>{p.name}</strong></button>{!silver&&<Badge tone="gold">Gold</Badge>}</td><td>{p.rows.length} {p.rows.length===1?'booking':'bookings'}</td>{silver&&<td>{p.qty/30} Peti</td>}<td><strong>{kg(p.qty)}</strong></td><td><strong>{kg(p.done)}</strong></td>{silver&&<td>{kg(p.actual||0)}</td>}<td><strong>{kg(p.qty-p.done)}</strong></td>{!silver&&<td/>}<td>{p.rows.length>1?<Badge tone={silver?'gold':'blue'}>Multiple rates</Badge>:money(p.rows[0].rate+p.rows[0].premium)+` /${silver?'kg':'10g'}`}</td><td><strong>{money(p.total)}</strong></td>{!silver&&<td/>}</tr>
    {(expanded[p.name]||all)&&<tr><td colSpan={header.length}><div className="nested"><table className="data-table"><thead><tr><th>{purchase?'Purchase':'Booking'} Date</th>{silver&&<th>{purchase?'Peti':'Booked Peti'}</th>}<th>{purchase?'Purchased':'Booked'} {silver?'KG':'Qty'}</th>{(!silver||purchase)&&<th>{purchase?'Received':'Delivered'} {silver?'KG':'Qty'}</th>}{(!silver||purchase)&&<th>Pending {silver?'KG':'Qty'}</th>}<th>Premium</th><th>MCX Rate /{silver?'kg':'10g'}</th><th>Net Rate /{silver?'kg':'10g'}</th>{silver&&!purchase&&<th>Rate Status</th>}<th>Actions</th></tr></thead><tbody>
     {p.rows.map(r=><React.Fragment key={r.id}><tr><td>{!silver&&<input type="checkbox" aria-label={`Select ${r.id}`} checked={!!selected[r.id]} onChange={()=>setSelected(s=>({...s,[r.id]:!s[r.id]}))}/>} <span title={r.id}>{r.date}</span></td>{silver&&<td>{r.qty/30} Peti</td>}<td>{kg(r.qty)}</td>{(!silver||purchase)&&<td>{kg(r.done)}</td>}{(!silver||purchase)&&<td>{kg(r.qty-r.done)}</td>}<td>{r.premium.toLocaleString('en-IN')}</td><td>{r.rate?money(r.rate):'—'}</td><td>{r.rate?money(r.rate+r.premium):'—'}</td>{silver&&!purchase&&<td><Badge tone={r.rate?'green':'red'}>{r.rate?'Rate Fixed':'MCX Pending'}</Badge></td>}<td><div className="actions"><Button aria-label={`${purchase?'Record receipt':'Select delivery'} ${r.id}`} onClick={()=>purchase?toggleReceipt(p,r):onDelivery?.(metal,p.name,r.id)}><Icon name="truck" size={18}/></Button><Button aria-label={`Edit ${r.id}`} onClick={()=>{setEdit(edit===r.id?null:r.id);setPremium(String(r.premium));}}><Icon name="edit" size={18}/></Button><Button variant="delete-entry" aria-label={`Delete ${r.id}`} title={`Delete booking ${r.id}`} onClick={()=>deleteEntry(p,r)}><Icon name="trash" size={18}/></Button></div></td></tr>
      {edit===r.id&&<tr><td colSpan="10"><form className="form-strip" onSubmit={e=>{e.preventDefault();setParties(ps=>ps.map(x=>({...x,rows:x.rows.map(y=>y.id===r.id?{...y,premium:Number(premium)}:y)})));setEdit(null);notify?.(`Booking ${r.id} updated`);}}><strong>Edit {r.id}</strong><label className="field">Premium<input type="number" value={premium} onChange={e=>setPremium(e.target.value)} required/></label><Button type="submit" variant="primary">Save Changes</Button><Button type="button" onClick={()=>setEdit(null)}>Cancel</Button></form></td></tr>}
      {purchase&&receipt===`${p.name}|${r.id}`&&<tr><td colSpan="10"><form className="form-strip" onSubmit={e=>{e.preventDefault();saveReceipt(p,r);}}><strong><Icon name="truck"/> Record Receipt</strong><label className="field">Received Qty<input aria-label="Received quantity" type="number" step="0.001" value={qty} onChange={e=>setQty(e.target.value)} required/><small>Maximum {kg(r.qty-r.done)}</small></label><label className="field">Net Rate (read-only)<input readOnly value={`${money(r.rate+r.premium)} /${silver?'kg':'10g'}`}/></label>{silver?<><label className="field">Actual Weight<input type="number" step="0.001" value={actual} onChange={e=>setActual(e.target.value)} required/></label><label className="field">Bar Number<input value={bar} onChange={e=>setBar(e.target.value)} required/></label></>:<label className="field">Receipt Date<input type="date" defaultValue="2026-11-06" required/></label>}<Button type="submit" variant="primary">Save Receipt</Button><Button type="button" onClick={()=>{setReceipt(null);setError('');}}>Cancel</Button>{error&&<span role="alert">{error}</span>}</form></td></tr>}
     </React.Fragment>)}
    </tbody></table></div></td></tr>}
   </React.Fragment>)}
   {!filtered.length&&<tr><td colSpan={header.length} className="empty">No matching {purchase?'suppliers':'customers'}. Try another name or booking number.</td></tr>}
  </tbody></table></div>
 </section>;
}

