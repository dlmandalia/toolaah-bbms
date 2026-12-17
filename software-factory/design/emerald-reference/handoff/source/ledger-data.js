export const ledgerFixtures = [
 {id:'pritam',name:'PRITAM BULLION',direction:'sales',booked:10,delivered:2,total:'₹14,50,98,466.80',records:[{id:'G-1024',date:'2026-10-29',qty:3,delivered:0,rate:142125,status:'Pending'},{id:'G-1025',date:'2026-10-30',qty:7,delivered:2,rate:140531,status:'Partially delivered'}]},
 {id:'dmr',name:'DMR',direction:'sales',booked:6,delivered:0,total:'₹8,67,96,000.00',records:[{id:'G-1026',date:'2026-10-31',qty:4,delivered:0,rate:144660,status:'Pending'},{id:'G-1027',date:'2026-11-01',qty:2,delivered:0,rate:144660,status:'Pending'}]},
 {id:'anant',name:'ANANT BULLION',direction:'sales',booked:2,delivered:0,total:'₹2,87,96,200.00',records:[{id:'G-1028',date:'2026-11-02',qty:1,delivered:0,rate:143981,status:'Pending'},{id:'G-1029',date:'2026-11-03',qty:1,delivered:0,rate:143981,status:'Pending'}]},
 {id:'mandalia',name:'MANDALIA METALS',direction:'purchases',booked:3,delivered:1,total:'₹4,32,60,000.00',records:[{id:'P-3001',date:'2026-11-06',qty:1,delivered:1,rate:144000,status:'Received'},{id:'P-3002',date:'2026-11-06',qty:2,delivered:0,rate:145300,status:'Pending'}]},
 {id:'city',name:'CITY BULLION',direction:'purchases',booked:2,delivered:0,total:'₹2,88,40,000.00',records:[{id:'P-3003',date:'2026-11-06',qty:2,delivered:0,rate:144200,status:'Pending'}]}
];
export const weight = n => Number(n).toFixed(3)+' kg';
export const money = n => '₹'+Number(n).toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2});
export const dateLabel = d => new Date(d+'T12:00:00').toLocaleDateString('en-GB',{day:'2-digit',month:'short',year:'numeric'});

export const silverRateBasis = '/kg';
export const silverPetiKg = 30;
export const silverFixtures = [
 {id:'chintamani',name:'CHINTAMANI',direction:'sales',booked:150,delivered:0,total:'Rate pending',records:[{id:'S-2103',date:'2026-10-29',qty:30,delivered:0,rate:180000},{id:'S-2104',date:'2026-10-30',qty:30,delivered:0,rate:181000},{id:'S-2105',date:'2026-10-31',qty:30,delivered:0,rate:180500},{id:'S-2106',date:'2026-11-06',qty:30,delivered:0,rate:null},{id:'S-2107',date:'2026-11-06',qty:30,delivered:0,rate:null}]},
 {id:'nakoda',name:'NAKODA',direction:'sales',booked:60,delivered:0,total:'₹1,08,00,000.00',records:[{id:'S-2108',date:'2026-11-01',qty:60,delivered:0,rate:180000}]},
 {id:'moonstar',name:'MOONSTAR',direction:'sales',booked:60,delivered:0,total:'₹1,08,00,000.00',records:[{id:'S-2109',date:'2026-11-02',qty:60,delivered:0,rate:180000}]},
 {id:'sunita',name:'SUNITA',direction:'sales',booked:90,delivered:0,total:'₹1,62,00,000.00',records:[{id:'S-2110',date:'2026-11-03',qty:90,delivered:0,rate:180000}]},
 {id:'silverhouse',name:'SILVER HOUSE',direction:'purchases',booked:120,delivered:60,total:'₹2,16,00,000.00',records:[{id:'SP-3001',date:'2026-11-06',qty:120,delivered:60,rate:180000}]},
 {id:'metalsuppliers',name:'METAL SUPPLIERS',direction:'purchases',booked:30,delivered:0,total:'₹54,00,000.00',records:[{id:'SP-3002',date:'2026-11-06',qty:30,delivered:0,rate:180000}]}
];
export function checkSilverFixtureUnits() {
 const sales=silverFixtures.filter(p=>p.direction==='sales');
 const rows=sales.flatMap(p=>p.records);
 return {booked:sales.reduce((n,p)=>n+p.booked,0),delivered:rows.reduce((n,r)=>n+r.delivered,0),pending:rows.reduce((n,r)=>n+r.qty-r.delivered,0),ratePending:rows.filter(r=>r.rate==null).reduce((n,r)=>n+r.qty,0),rateBasis:silverRateBasis,petiKg:silverPetiKg};
}
export const rateLabel = value => value == null ? 'Pending' : money(value);
// Source summaries intentionally include illustrative approved fixture values.
// Apply only explicit demo-row changes, without deriving monetary totals.
export function mergeSavedBookings(base, saved, metal) {
 const parties=base.map(p=>({...p,records:p.records.map(r=>({...r}))}));
 Object.values(saved).filter(r=>r.metal===metal).forEach(raw=>{
  const direction=raw.kind==='PURCHASE'?'purchases':'sales';
  let party=parties.find(p=>p.name===raw.party&&p.direction===direction);
  if(!party){party={id:'saved-'+metal+'-'+direction+'-'+raw.party,name:raw.party,direction,booked:0,delivered:0,total:'Review total',records:[]};parties.push(party)}
  const old=party.records.find(r=>r.id===raw.id);
  const row={id:raw.id,date:raw.date,qty:Number(raw.qty),delivered:Number(raw.confirmed)||0,rate:raw.rate==null?null:Number(raw.rate),selectedQty:Number(raw.selected)||0,preparationDate:raw.date};
  party.booked+=row.qty-(old?.qty||0);party.delivered+=row.delivered-(old?.delivered||0);party.total='Review total';
  party.records=old?party.records.map(r=>r.id===row.id?row:r):[...party.records,row];
 });return parties;
}
