// アプリの対局と同じ作り（棋風・序盤の作戦・Lvの補正）の人間らしいAIを、目盛りの基準のAIと指させる
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const S=require(W+'style.js');const{makeEngine}=require(W+'eng.js'),{makeHum,humPick}=require('./hum2.js');const J=f=>JSON.parse(fs.readFileSync(W+f)),B=f=>Buffer.from(J(f),'base64');
const A=fs.readFileSync(W+'app.js','utf8'),MAXL=17,clamp=(x,a,b)=>Math.max(a,Math.min(b,x));const LV=eval(A.match(/const LV=(\[\[.*?\]\]);/)[1]);let HL=eval(A.match(/const HL=(\[\[.*?\]\]);/)[1]);
const hlPar=eval('('+A.match(/const hlPar=(x=>\{.*?\});\n/)[1]+')');
const[,,pt,jobs,SEC]=process.argv,P0=Pos.sfen(START),out=`r${pt}.jsonl`;if(process.env.HL)HL=eval(process.env.HL);
(async()=>{const E=await makeEngine(B('engine.json'),new Uint8Array(B('nn.json'))),H=await makeHum(B('humw.json'),J('hum.json'));const T=Date.now();let g=+pt;const Jb=JSON.parse(jobs);const pick=w=>{let z=Math.random()*w.reduce((a,b)=>a+b,0),k=0;for(;k<w.length-1;k++)if((z-=w[k])<0)break;return k;};
while(Date.now()-T<SEC*1000)for(const[L,v]of Jb){g+=1;const me=(g>>1)&1,id='ascm'[Math.random()*4|0],sy=v=='n'?null:S.STYLE[id],mv=[];let p=P0,bk='',bf=0,low=[0,0],res=0,nds=0,nc=0;
 for(let i=0;i<260;i++){E.set(P0,mv);const lg=E.legal();if(!lg.length){res=(i&1)==me?-1:1;break;}if((E.e.repcount()&15)>=4)break;let m=null,b=0;
  if((i&1)==me){const f=S.isFuri(p,me^1);if(sy){if(!bk||f&&!bf&&i<24&&!S.isFuri(p,me)){bf=f?1:0;bk=S.repPick(id,f,{},[]);}bk=S.openPlan(bk,p,me,id,f,i);if(i<34&&!p.check()){const c=S.openMoves(bk,p,me,mv,new Set(lg)).slice(0,4);if(c.length){E.set(P0,mv);const a=E.go(8000,1)[0].sc;for(const x of c){E.set(P0,mv);E.e.push(x);const l=E.go(8000,1),o=l.length?-l[0].sc:31999;if(a-o<(i<18?180:140)){m=x;b=a;break;}}}}}
   if(m==null){const lv=v=='o'?L+(sy.o||0):L,par=[...hlPar(lv),undefined,v[0]=='t'?+v.slice(1):0],R=humPick(E,H,P0,mv,par);nds+=R.nd;nc++;b=R.b;const LL=sy?S.openTrim(p,R.r,i,bk):R.r,U=LL.map(x=>{let u=x[2];if(sy){const f=S.feat(p,x[0],i);let z=0;for(const k in sy.w)z+=sy.w[k]*f[k];u+=clamp(z*.55,-1.6,1.6);}return u;}),mx=Math.max(...U);m=LL[pick(U.map(u=>Math.exp(u-mx)))][0];}}
  else{E.e.seed((Math.random()*1e9)|0);E.set(P0,mv);E.e.pick(...LV[L]);const o=new Int32Array(E.e.memory.buffer,E.e.outptr(),3);m=o[0];b=o[2];}
  if(b<-2500){if(++low[i&1]>=3){res=(i&1)==me?-1:1;break;}}else low[i&1]=0;mv.push(m);p=p.play(m);}
 fs.appendFileSync(out,JSON.stringify([L,v,res,mv.length,Math.round(nds/(nc||1)),id])+'\n');}})();
