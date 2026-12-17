export function normalizeCompanyPhone(value){const cleaned=String(value||'').trim().replace(/[\s().-]/g,'');return /^\+[1-9]\d{6,14}$/.test(cleaned)?cleaned:null;}
