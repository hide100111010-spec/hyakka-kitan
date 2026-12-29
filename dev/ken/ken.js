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
const WD=JSON.parse(fs.readFileSync('wide.json')),JB=J('jdb.json').P;const Z=[...J('zukan.json').filter(e=>e.k=='s'),...J('joseki.json').map(c=>({n:'jo:'+c.id,cat:'',mv:Array.isArray(c.mv)?c.mv:c.mv.split(' ')}))].filter((e,i)=>only?e.n==only:i%pn==pi);
for(const e of Z){if(DONE.has(e.n))continue;const T=Date.now(),mv=e.mv.map(unusi),trap=e.cat=='奇襲・ハメ手',deep=/4五角/.test(e.n),N=deep?450000:trap?300000:200000,cap=deep?170:trap?60:e.cat=='速攻・力戦'?36:28,O=new Set();
 let p=P0;for(let i=0;i<mv.length;i++){const h0=jhash(pk(p));if(i>=4&&!WD[h0]&&!JB[h0]){const x=node(mv.slice(0,i),p,150000,mv[i]);if(x)O.add(x);}p=p.play(mv[i]);}
 // 見込みの大きい枝から順に広げる。悪手のあとは、とがめる手順を1本だけ追う
 let Q=[{mv,p,w:1,bad:0}],c=0;const max=mv.length+(deep?22:trap?16:12);while(Q.length&&c<cap){Q.sort((a,b)=>b.w-a.w);const q=Q.shift(),was=C.has(jhash(pk(q.p))),x=node(q.mv,q.p,N);if(!x||O.has(x))continue;O.add(x);if(!was)c++;if(q.mv.length>=max)continue;const best=x.best;
  let L=x.m.map(a=>({a,d:best-a.v}));if(q.bad)L=L.slice(0,1);const s=L.map(z=>Math.exp(-z.d*22)*.7+(z.a.hp||0)*.5),t=s.reduce((a,b)=>a+b);
  L.forEach((z,i)=>{if(best>.97||best<.03)return;Q.push({mv:[...q.mv,z.a.m],p:q.p.play(z.a.m),w:q.w*(L.length>1?s[i]/t:.93),bad:q.bad||z.d>.1});});}
 // 先まで調べた枝の評価を手前へ戻す
 const by=new Map([...O].map(x=>[x.h,x])),M=new Map();const back=(x,d=0)=>{if(M.has(x.h))return M.get(x.h);M.set(x.h,x.best);for(const a of x.m){const y=by.get(jhash(pk(x.p.play(a.m))));if(y&&d<60)a.v=1-back(y,d+1);}x.m.sort((a,b)=>b.v-a.v);const v=x.m[0].v;M.set(x.h,v);return v;};for(const x of O)back(x);
 const R={};for(const x of O){R[x.h]=x.m.slice(0,6).map(a=>{const d=x.m[0].v-a.v,r=[usi(a.m),Math.round(a.v*100),Math.round((a.hp||0)*100)];if(d>=.08){const y=by.get(jhash(pk(x.p.play(a.m))));let L=[a.m,...a.pv.slice(1)];if(y){L=[a.m];let z=y;while(z&&L.length<8){const b=z.m[0];L.push(b.m);z=by.get(jhash(pk(z.p.play(b.m))));}}r.push(L.slice(0,8).map(usi).join(' '));}return r;});}
 fs.appendFileSync(OUT,JSON.stringify({n:e.n,R})+'\n');console.log(e.n,Object.keys(R).length,'局面',((Date.now()-T)/1000|0)+'秒');}
})();
