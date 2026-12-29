const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const{makeEngine}=require(W+'eng.js');const B=f=>Buffer.from(JSON.parse(fs.readFileSync(W+f)),'base64');const pi=+process.argv[2];
(async()=>{const E=await makeEngine(B('engine.json'),new Uint8Array(B('nn.json')));const P0=Pos.sfen(START),L=JSON.parse(fs.readFileSync('samp.json')).filter((_,i)=>i%2==pi);
const ev=(m,u)=>{E.set(P0,m);const r=E.go(50000,1);if(!r.length)return 0;const v=wp(r[0].sc);return(m.length&1)==u?v:1-v;};
for(const x of L){const o=x.g.map(([u,i,z,mv])=>{const m=mv.split(' ').map(unusi);return[ev(m.slice(0,Math.max(0,i-13)),u),ev(m.slice(0,i+1),u),ev(m.slice(0,Math.min(m.length,i+13)),u),z];}),a=k=>o.reduce((s,y)=>s+y[k],0)/o.length;
// 組む前の評価が互角(45〜55)だった局だけの成績
const q=o.filter(y=>y[0]>.44&&y[0]<.56);console.log(JSON.stringify({d:x.d,n:x.n,b:+a(0).toFixed(3),at:+a(1).toFixed(3),af:+a(2).toFixed(3),qn:q.length,qz:+(q.reduce((s,y)=>s+y[3],0)/q.length).toFixed(3),qat:+(q.reduce((s,y)=>s+y[1],0)/q.length).toFixed(3),qaf:+(q.reduce((s,y)=>s+y[2],0)/q.length).toFixed(3)}));}})();
