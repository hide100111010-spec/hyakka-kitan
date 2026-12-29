// 図鑑の戦法の「その先」の分岐を作る。強い手（エンジン）と、人が指しやすい手（人の指し手の予測）を枝にする。node ken.js 番号 台数
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const{makeEngine}=require(W+'eng.js'),{makeHum}=require(W+'hum.js');
eval(fs.readFileSync(W+'jis.js','utf8').match(/const jhash=.*/)[0].replace('const ','globalThis.'));const pk=p=>p.sfen().replace(/ \d+$/,'');const J=f=>JSON.parse(fs.readFileSync(W+f)),b=f=>Buffer.from(J(f),'base64');
const[,,pi,pn,only]=process.argv;const OUT=`out${only?'x':pi}.jsonl`;
(async()=>{const E=await makeEngine(b('engine.json'),new Uint8Array(b('nn.json'))),H=await makeHum(b('humw.json'),J('hum.json'));const P0=Pos.sfen(START),C=new Map();
const DONE=new Set(fs.existsSync(OUT)?fs.readFileSync(OUT,'utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l).n):[]);
function node(mv,p,N,line){const h=jhash(pk(p));let x=C.get(h);if(!x){E.set(P0,mv);const L=E.legal();if(!L.length)return null;E.set(P0,mv);const A=E.go(N,4).map(a=>({m:a.m,v:wp(a.sc),pv:a.pv.slice(0,8)}));const pr=H.prob(p,L,mv,1300),hp=new Map(L.map((m,i)=>[m,pr[i]]));x={h,p,m:[],best:A[0].v};
  for(const a of A)if(A[0].v-a.v<=.055||a===A[0])x.m.push({...a,hp:hp.get(a.m)});
  const add=(m,f)=>{if(x.m.some(z=>z.m==m))return;let a=A.find(z=>z.m==m);if(!a){E.set(P0,[...mv,m]);const r=E.go(N/3,1);a=r.length?{m,v:1-wp(r[0].sc),pv:[m,...r[0].pv.slice(0,8)]}:{m,v:1,pv:[m]};}x.m.push({...a,hp:hp.get(m)});};x.add=add;
  for(const[m,q]of[...hp].sort((a,b)=>b[1]-a[1]).slice(0,3))if(q>=.13)add(m);x.m.sort((a,b)=>b.v-a.v);C.set(h,x);}
 if(line!=null){x.add(line);x.m.sort((a,b)=>b.v-a.v);}return x;}
const WD=JSON.parse(fs.readFileSync('wide.json')),JB=J('jdb.json').P;const K=J('ken.json'),k=x=>{const[a,b]=x.split('.');return a+b.slice(0,3)},Z=J('zukan.json').filter(e=>e.k=='s').filter((e,i)=>i%pn==pi);const R={};
for(const e of Z){let mv=e.mv.map(unusi),p=P0,d=0;for(const m of mv)p=p.play(m);while(d<12){const h=jhash(pk(p));let s=(K[k(h)]||WD[h]?.split(';').slice(1).join(';')||JB[h]?.m[0][0]||'').split(';')[0].split(',')[0];if(!s){const x=node(mv,p,200000);if(!x||x.best>.95||x.best<.05)break;R[h]=x.m.slice(0,5).map(a=>[usi(a.m),Math.round(a.v*100),Math.round((a.hp||0)*100),...(x.best-a.v>=.08?[a.pv.map(usi).join(' ')]:[])]);s=R[h][0][0];}const m=unusi(s);mv=[...mv,m];p=p.play(m);d++;}}
fs.writeFileSync(`out${+pi+2}.jsonl`,JSON.stringify({n:'ext',R})+'\n');console.log(Object.keys(R).length);})();
