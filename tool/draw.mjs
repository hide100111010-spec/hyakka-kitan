// jobs/now.json の内容を Gemini に描いてもらい、out/ に置く。1回の上限は MAX 枚。すでにある絵は描かない
import fs from 'node:fs';
const MAX=12,J=JSON.parse(fs.readFileSync('jobs/now.json','utf8')),KEY=process.env.GEMINI_API_KEY,log=[];
const clean=s=>String(s).split(KEY||'\0').join('***').slice(0,600);
const mt=b=>b[0]==0x89?'image/png':b[0]==0xff?'image/jpeg':'image/webp';
const find=o=>{let r=null;const go=x=>{if(!x||typeof x!='object')return;if(x.type=='image'&&typeof x.data=='string')r=x;for(const v of Object.values(x))go(v);};go(o.steps||o);return r;};
let n=0;if(!KEY)log.push({err:'GEMINI_API_KEY が登録されていません'});
else for(const it of J.items){if(n>=MAX){log.push({id:it.id,err:'上限'});continue;}if(['png','jpg','webp'].some(e=>fs.existsSync(`out/${it.id}.${e}`))){log.push({id:it.id,skip:1});continue;}
 try{const refs=it.refs.map(p=>{const f=fs.existsSync(p)?p:['png','jpg','webp'].map(e=>`${p}.${e}`).find(q=>fs.existsSync(q));if(!f)throw Error('お手本がない: '+p);const b=fs.readFileSync(f);return{type:'image',mime_type:mt(b),data:b.toString('base64')};});
  n++;const r=await fetch('https://generativelanguage.googleapis.com/v1beta/interactions',{method:'POST',headers:{'x-goog-api-key':KEY,'Content-Type':'application/json'},body:JSON.stringify({model:J.model,input:[{type:'text',text:it.prompt},...refs],response_format:{type:'image',aspect_ratio:it.ratio||J.ratio,image_size:it.size||J.size}})});
  const t=await r.text();if(!r.ok){log.push({id:it.id,status:r.status,err:clean(t)});if([400,401,403,429].includes(r.status))break;continue;}
  const o=JSON.parse(t),im=find(o);if(!im){log.push({id:it.id,err:'絵がない',body:clean(t)});continue;}const b=Buffer.from(im.data,'base64'),e={'image/png':'png','image/jpeg':'jpg','image/webp':'webp'}[mt(b)];fs.writeFileSync(`out/${it.id}.${e}`,b);log.push({id:it.id,ok:b.length,usage:o.usage});
 }catch(e){log.push({id:it.id,err:clean(e.message)});}}
fs.writeFileSync('out/log.json',JSON.stringify({job:J.name,at:new Date().toISOString(),asked:n,log},null,1));console.log(JSON.stringify(log).slice(0,3000));
