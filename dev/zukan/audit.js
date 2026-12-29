// 図鑑の戦法・囲いの手順を1手ずつ調べる。1手で勝率を大きく落とす手（作った側）と、最後の局面の評価を出す
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const{makeEngine}=require(W+'eng.js');const B=f=>Buffer.from(JSON.parse(fs.readFileSync(W+f)),'base64');
(async()=>{const E=await makeEngine(B('engine.json'),new Uint8Array(B('nn.json')));const P0=Pos.sfen(START),Z=JSON.parse(fs.readFileSync(W+'zukan.json')).filter(e=>e.mv);
for(const e of Z){const mv=e.mv.map(unusi);let p=P0,pr=null;const o=[];let q=null;const v=[];for(let i=0;i<=mv.length;i++){E.set(P0,mv.slice(0,i));const L=E.legal();if(i<mv.length&&!L.includes(mv[i])){o.push('反則手'+(i+1));break;}const r=E.go(40000,1);v.push(r.length?wp(r[0].sc):1);}
for(let i=0;i<mv.length&&v[i+1]!=null;i++){const d=v[i]-(1-v[i+1]);if(d>.07)o.push(`${i+1}${mname(p,mv[i],pr)}${i%2==e.s?'':'(相手)'} -${Math.round(d*100)}`);p=p.play(mv[i]);pr=mv[i];}
const f=v.at(-1),me=(mv.length%2)==e.s?f:1-f;console.log(e.k,e.n,e.cat,mv.length+'手','作った側'+Math.round(me*100)+'%',o.join(' / '));}})();
