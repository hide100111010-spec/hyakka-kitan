// アプリの対局と同じ作り（棋風・序盤の作戦・Lvの補正）の人間らしいAIを、目盛りの基準のAIと指させる
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const S=require(W+'style.js');const{makeEngine}=require(W+'eng.js'),{makeHum,humPick}=require('./hum2.js');const J=f=>JSON.parse(fs.readFileSync(W+f)),B=f=>Buffer.from(J(f),'base64');
const A=fs.readFileSync(W+'app.js','utf8'),MAXL=17,clamp=(x,a,b)=>Math.max(a,Math.min(b,x));const LV=eval(A.match(/const LV=(\[\[.*?\]\]);/)[1]);let HL=eval(A.match(/const HL=(\[\[.*?\]\]);/)[1]);
const hlPar=eval('('+A.match(/const hlPar=(x=>\{.*?\});\n/)[1]+')');
const{jhash}=require(W+'jis.js'),JD=J('jdb.json'),KW=J('kdb.json'),KE=J('ken.json'),xM=new Map(),xLnM=new Map(),xLn=()=>xLnM,kingBad=S.kingBad,RFU=S.RFU,isFuri=S.isFuri;const xNode=p=>JD.P[jhash(pk(p))]||null;
const pk=p=>p.sfen().replace(/ \d+$/,'');
const wpick=w=>{let x=Math.random()*w.reduce((a,b)=>a+b,0);for(let i=0;i<w.length;i++)if((x-=w[i])<0)return i;return 0;};
const hkey=p=>{const[a,b]=jhash(pk(p)).split('.');return a+b.slice(0,3);};
function xN(p){const b=xNode(p),h=hkey(p),c=xM.get(h),ln=xLn();if(c&&c.b===b&&c.l===ln)return c.v;const m=b?[...b.m]:[],has=new Map(m.map(z=>[z[0],z])),Z=[0,0,0,0,0,0],N=[null,null,null,null,null,null];let hn=b?.h||0;const put=u=>{let z=has.get(u);if(!z){z=[u,Z,N,0,null,null];z.x={};m.push(z);has.set(u,z);}return z;};
 const w=KW[h];if(w){const[a,...L]=w.split(';'),[n,q]=a.split(',').map(Number);if(!b)hn=q;for(const l of L){const[u,c1,w1,c2,w2]=l.split(','),z=put(u);if(!z.x)continue;Object.assign(z.x,{n:+c1,N:n,w:w1?+w1:null,sh:n>=20||n>=q?+c1/n:+c2/q});z[3]=+c2||0;z[4]=w2?+w2:null;}}
 const e=KE[h];if(e){let best=null;for(const l of e.split(';')){const[u,v,,L]=l.split(','),z=put(u);best??=+v;z[5]??=+v;if(z.x){z.x.ev=+v;z.x.best=+v>=best-1;if(L)z.x.ln=L;}}}
 const lm=ln.get(h);if(lm)for(const[k,n]of lm){const z=put(usi(k));z.nm=n;}
 const v=m.length?{n:b?.n||Z,h:hn,m,b:!!b}:null;xM.set(h,{b,l:ln,v});if(xM.size>4000)xM.clear();return v;}
const dbCap=(l,sd)=>l<4.5?0:Math.round((l-3)*4)+(sd>>>3)%7-3;
function dbMv(p,l,lg){const n=JD&&xN(p);if(!n)return[];let L=n.n.length-1;while(L>=0&&n.n[L]<20)L--;const hi=clamp((l-8)/6,0,1),bs=Math.max(...n.m.map(z=>z[5]??-1)),o=[];
 for(const z of n.m){const m=unusi(z[0]),x=z.x;if(!lg.has(m)||kingBad(p,m)||x?.ln||z[5]!=null&&z[5]<bs-4)continue;const a=L>=0?z[1][L]/n.n[L]:null,h=n.h>=20?z[3]/n.h:null,w=x?x.sh??(x.ev!=null?x.best?.5:.1:z.nm?.2:0):a==null?h??0:h==null?a:a*hi+h*(1-hi);if(w>=.04)o.push([m,w]);}return o;}
const dbSort=(L,p,l,lg,k)=>{const D=dbMv(p,l,lg);if(!D.length||!L.length)return L;const W=new Map(D),w=m=>W.get(m)||0,q=[...L].sort((a,b)=>w(b)-w(a));if(w(q[0])>=.08)return q;const t=D.sort((a,b)=>b[1]-a[1])[0],sw=RFU.has(k)&&!isFuri(p,p.s),mvR=!DROP(t[0])&&T(p.piece(t[0]))==6;return t[1]>=(sw?.6:.4)&&!(mvR&&!p.b[TO(t[0])]&&isFuri(p.play(t[0]),p.s)!=RFU.has(k))?[t[0],...q]:q;};
const[,,pt,jobs,SEC]=process.argv,P0=Pos.sfen(START),out=`k${pt}.jsonl`;if(process.env.HL)HL=eval(process.env.HL);
(async()=>{const E=await makeEngine(B('engine.json'),new Uint8Array(B('nn.json'))),H=await makeHum(B('humw.json'),J('hum.json'));const T=Date.now();let g=+pt;const Jb=JSON.parse(jobs);const pick=w=>{let z=Math.random()*w.reduce((a,b)=>a+b,0),k=0;for(;k<w.length-1;k++)if((z-=w[k])<0)break;return k;};
while(Date.now()-T<SEC*1000&&g<+pt+240)for(const[L,v]of Jb){g+=1;const me=(g>>1)&1,id='ascm'[Math.random()*4|0],sy=v=='n'?null:S.STYLE[id],mv=[];let p=P0,bk='',bf=0,low=[0,0],sd=Math.random()*1e9|0,res=0,nds=0,nc=0,dn=0,fin=0;
 for(let i=0;i<260;i++){E.set(P0,mv);const lg=E.legal();if(!lg.length){res=(i&1)==me?-1:1;break;}if((E.e.repcount()&15)>=4)break;let m=null,b=0;
  if((i&1)==me){const f=S.isFuri(p,me^1);if(sy){if(!bk||f&&!bf&&i<24&&!S.isFuri(p,me)){bf=f?1:0;bk=S.repPick(id,f,{},[]);}bk=S.openPlan(bk,p,me,id,f,i);if(i<34&&!p.check()){const c0=S.openMoves(bk,p,me,mv,new Set(lg)),c=(v[1]=='D'&&i<dbCap(L,sd)?dbSort(c0,p,L,new Set(lg),bk):c0).slice(0,4);if(c.length){E.set(P0,mv);const a=E.go(8000,1)[0].sc;for(const x of c){E.set(P0,mv);E.e.push(x);const l=E.go(8000,1),o=l.length?-l[0].sc:31999;if(a-o<(i<18?180:140)){m=x;b=a;break;}}}}}
   if(m==null&&v[1]=='D'&&!p.check()&&i<dbCap(L,sd)){const G=dbMv(p,L,new Set(lg));if(G.length){const f=G[wpick(G.map(x=>x[1]))][0],q=[f,...G.sort((a,b)=>b[1]-a[1]).map(x=>x[0]).filter(m=>m!=f)].slice(0,3);E.set(P0,mv);const a=E.go(8000,1)[0].sc;for(const x of q){E.set(P0,mv);E.e.push(x);const l=E.go(8000,1);if(a-(l.length?-l[0].sc:31999)<100){m=x;b=a;dn++;break;}}}}
   if(m==null){const lv=v=='o'?L+(sy.o||0):L,par=[...hlPar(lv),undefined,3.6],R=humPick(E,H,P0,mv,par);nds+=R.nd;nc++;b=R.b;const LL=sy?S.openTrim(p,R.r,i,bk):R.r,U=LL.map(x=>{let u=x[2];if(sy){const f=S.feat(p,x[0],i);let z=0;for(const k in sy.w)z+=sy.w[k]*f[k];u+=clamp(z*.55,-1.6,1.6);}return u;}),mx=Math.max(...U);m=LL[pick(U.map(u=>Math.exp(u-mx)))][0];}}
  else if(dbMv(p,14,new Set(lg)).length){const G=dbMv(p,14,new Set(lg));m=G[wpick(G.map(x=>x[1]))][0];}
  else{E.e.seed((Math.random()*1e9)|0);E.set(P0,mv);E.e.pick(...LV[L]);const o=new Int32Array(E.e.memory.buffer,E.e.outptr(),3);m=o[0];b=o[2];}
  {const G=dbMv(p,14,new Set(lg));if(!G.length&&!fin){fin=i;}if(fin||i>60)break;}
  if(b<-2500){if(++low[i&1]>=3){res=(i&1)==me?-1:1;break;}}else low[i&1]=0;mv.push(m);p=p.play(m);}
 fs.appendFileSync(out,JSON.stringify([L,v,res,mv.length,Math.round(nds/(nc||1)),id,dn,fin||61])+'\n');}})();
