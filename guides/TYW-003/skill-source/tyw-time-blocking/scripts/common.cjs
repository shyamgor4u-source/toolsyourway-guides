const text=v=>typeof v==='string'?v.trim():'';
function fail(message){throw new Error(message);}
function array(v,name){if(!Array.isArray(v))fail(name+' must be a list.');return v;}
function date(v){if(typeof v!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(v))return NaN;const n=Date.parse(v+'T00:00:00Z');return Number.isFinite(n)&&new Date(n).toISOString().slice(0,10)===v?n:NaN;}
function needDate(v,name){const n=date(v);if(!Number.isFinite(n))fail(name+' must be a real YYYY-MM-DD date.');return n;}
function number(v,min,max,name){if(typeof v!=='number'||!Number.isFinite(v)||v<min||v>max)fail(name+' must be a number from '+min+' to '+max+'.');return v;}
function integer(v,min,max,name){number(v,min,max,name);if(!Number.isInteger(v))fail(name+' must be a whole number.');return v;}
function duplicateIds(rows,key='id'){const counts=new Map();for(const r of rows){const id=text(r?.[key]);if(id)counts.set(id,(counts.get(id)||0)+1);}return new Set([...counts].filter(([,n])=>n>1).map(([k])=>k));}
function minutes(v){if(typeof v!=='string'||!/^\d{2}:\d{2}$/.test(v))return NaN;const [h,m]=v.split(':').map(Number);return h<24&&m<60?h*60+m:NaN;}
function clock(v){return String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0');}
function tokens(v){return [...new Set(String(v).toLocaleLowerCase('en').split(/[^\p{L}\p{N}]+/u).filter(Boolean))];}
function recordErrors(r,required=[]){if(!r||typeof r!=='object'||Array.isArray(r))return ['Record must be an object.'];return required.filter(k=>!text(r[k])).map(k=>'Missing '+k+'.');}
function group(rows,key){const map=new Map();for(const row of rows){const k=row[key];if(!map.has(k))map.set(k,[]);map.get(k).push(row);}return [...map].map(([name,items])=>({name,items}));}
function sumDecimals(values){if(!values.length)return '0';const parts=values.map(value=>{const [base,expText='0']=String(value).toLowerCase().split('e');const [whole,fraction='']=base.split('.');let scale=fraction.length-Number(expText),units=BigInt(whole+fraction);if(scale<0){units*=10n**BigInt(-scale);scale=0;}return {units,scale};});const scale=Math.max(...parts.map(p=>p.scale));const total=parts.reduce((n,p)=>n+p.units*10n**BigInt(scale-p.scale),0n);const digits=total.toString().padStart(scale+1,'0');const s=scale?digits.slice(0,-scale)+'.'+digits.slice(-scale):digits;return s.includes('.')?s.replace(/0+$/,'').replace(/\.$/,''):s;}
module.exports={text,fail,array,date,needDate,number,integer,duplicateIds,minutes,clock,tokens,recordErrors,group,sumDecimals};
