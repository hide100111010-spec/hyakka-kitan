// 戦法・囲いごとに、先手が使ったとき・後手が使ったときの局数と勝ち数を数える
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const{senpo}=require(W+'senpo.js');const f=process.argv[2],C={},T=[0,0,0];let bad=0;
for(const l of fs.readFileSync(f,'utf8').trim().split('\n')){const[y,mv,r]=JSON.parse(l),s=r==='sente'?1:r==='gote'?0:typeof r=='number'?r:null;if(s==null)continue;T[0]++;T[1]+=s;const m=typeof mv[0]=='number'?mv:mv.map(unusi);let t;try{t=senpo(m);}catch(e){bad++;continue;}for(const x of t){const a=C[x.n]=C[x.n]||[0,0,0,0];a[x.c*2]++;a[x.c*2+1]+=x.c?1-s:s;}}
fs.writeFileSync(f.replace('.jsonl','.wr.json'),JSON.stringify({T,C}));console.log(f,T,'失敗',bad,Object.keys(C).length);
