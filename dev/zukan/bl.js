// 自分の手の並びと相手の手の並びから、エンジンが確かめながら手順を作る。node bl.js q.json out.json [番号の範囲]
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const{makeEngine}=require(W+'eng.js');
const fl=u=>{const f=c=>String(10-+c),r=c=>'abcdefghi'[8-'abcdefghi'.indexOf(c)];return u[1]=='*'?u[0]+'*'+f(u[2])+r(u[3]):f(u[0])+r(u[1])+f(u[2])+r(u[3])+(u[4]||'');};
(async()=>{const Q=JSON.parse(fs.readFileSync(process.argv[2])),[a,b]=(process.argv[4]||'0-999').split('-').map(Number),R=[];const E=await makeEngine(fs.readFileSync('/tmp/keep/engine.wasm'),fs.readFileSync('/tmp/keep/nn.bin')),P0=Pos.sfen(START);
for(const c of Q.slice(a,b)){const s=c.s,own=c.own.map(u=>s?fl(u):u),fx=c.fixo||null;let opp=fx?fx.split(' ').map(u=>(s==1)==/^[1-9*PLNSGBR]/.test('')?u:u):(c.oppx?c.oppx.split(' '):c.opp);
 // 相手の手: fixo は盤のそのままの書き方（s=0 なら後手の座標）、それ以外は相手から見た書き方
 let ol=fx?(s?fx.split(' '):fx.split(' ')):opp.map(u=>s?u:fl(u));if(!fx&&s==0&&opp.length==1&&/^[38]c/.test(opp[0]))ol=opp;
 let p=P0;const mv=[],nt=[];for(let i=0;own.length&&i<64;i++){E.set(P0,mv);const lg=E.legal(),A=E.go(120000,2);if(!A.length)break;let m=null;const me=(i&1)==s,L=me?own:ol;
  const lim=me?.30:fx?1:.07;for(let k=0;k<Math.min(L.length,me?3:4);k++){const x=unusi(L[k]);if(!lg.includes(x))continue;if(lim<1){E.set(P0,[...mv,x]);const l=wp(A[0].sc)-wp(-E.go(40000,1)[0].sc);if(l>lim)continue;if(me&&l>.08)nt.push(`${i+1}:${L[k]} 損${Math.round(l*100)}`);}m=x;L.splice(k,1);break;}
  if(m==null){m=A[0].m;if(me)nt.push(`${i+1}:*${usi(m)}`);}mv.push(m);p=p.play(m);}
 E.set(P0,mv);const z=E.go(400000,1)[0]||{sc:-9999},w=(mv.length&1)==s?wp(z.sc):1-wp(z.sc);R.push({n:c.n,mv:mv.map(usi),e:+w.toFixed(2),left:own});console.log(c.n,mv.length+'手',Math.round(w*100)+'%',own.length?'残り '+own:'',nt.join(' '));}
fs.writeFileSync(process.argv[3],JSON.stringify(R));})();
