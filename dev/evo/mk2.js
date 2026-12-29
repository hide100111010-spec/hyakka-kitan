// evo.json（年ごとの集計）と topics.json（解説）から、アプリ用の web/evo.json を作る。減った手の理由はエンジンで調べる
const W=(process.argv[2]||'/home/claude/shogi/web')+'/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'),require(W+'explain.js'),require(W+'yomi.js'));const{makeEngine}=require(W+'eng.js');
const un=f=>new Uint8Array(Buffer.from(JSON.parse(fs.readFileSync(W+f)),'base64')),X=JSON.parse(fs.readFileSync('evo.json')),TP=JSON.parse(fs.readFileSync('topics.json'));
(async()=>{const E=await makeEngine(un('engine.json'),un('nn.json')),P={},S0=Pos.sfen(START);let nr=0;
const HY=JSON.parse(fs.readFileSync('why.json'));let hh=0;
for(const id in X.br)for(const b of X.br[id]){if(P[b.h])continue;const pre=b.pre.map(unusi);let p=S0;for(const m of pre)p=p.play(m);const prev=pre.at(-1)??null;
 const ms=Object.entries(b.m).filter(([u,v])=>Math.max(...v[0].map(x=>x||0))>=15).sort((a,c)=>Math.max(...c[1][0].map(x=>x||0))-Math.max(...a[1][0].map(x=>x||0))).slice(0,4);if(ms.length<2)continue;
 const o={n:b.n,m:ms.map(([u,v])=>[u,...v])};P[b.h]=o;const last=v=>{for(let i=v.length-1;i>=0;i--)if(v[i]!=null)return i;return-1;};
 for(const[u,v]of ms){const li=last(v[0]);let hi=-1;v[0].forEach((x,i)=>{if(x!=null&&(hi<0||x>v[0][hi]))hi=i;});if(li<=hi||v[0][hi]<25||v[0][li]>15||v[0][hi]-v[0][li]<22)continue;
  const m=unusi(u);E.set(S0,pre);const A=E.go(500000,1)[0];E.set(S0,[...pre,m]);const R=E.go(500000,1)[0],sc=-R.sc,los=wp(A.sc)-wp(sc),rn=lineNames(p.play(m),R.pv,3,m),wn=v[1][hi],wl=(()=>{for(let i=v[1].length-1;i>hi;i--)if(v[1][i]!=null)return[X.y[i],v[1][i]];return null;})();let t='';
  if(los>=.05&&A.m!=m){let a=null;try{a=YM.alt(p,A.m,prev,{m,sc,pv:[m,...R.pv]},null);}catch(e){}t=a?.w>=4?a.s:`${rn[0]}と応じられると、${mname(p,A.m,prev)}と指すより勝率が約${Math.round(los*100)}%下がります。`;}
  else if(wn!=null&&wl&&wn-wl[1]>=8)t=`この手を選んだ側の勝率が、${X.y[hi]}年の${wn}%から${wl[0]}年は${wl[1]}%に下がりました。`;
  else t=los<.03?'エンジンで調べても、損な手ではありません。指しても大丈夫ですが、強いAIの好みが移りました。':`わずかに損（勝率で約${Math.round(los*100)}%）とわかり、選ばれなくなりました。`;
  // 代わりに増えた手
  const H=HY[[id,b.k+1,u].join(',')];if(H){hh++;t=H+(los>=.05?`（エンジンの計算では、勝率で約${Math.round(los*100)}%の損です）`:wn!=null&&wl&&wn-wl[1]>=8?`この手を選んだ側の勝率も、${wn}%から${wl[1]}%に下がりました。`:'');}
  const up=ms.filter(x=>x[0]!=u&&x[1][0][li]!=null).map(x=>[x[0],x[1][0][li]-(x[1][0][hi]||0),x[1][0][li]]).sort((a,c)=>c[1]-a[1])[0];if(up&&up[1]>0)t+=`代わりに増えたのは${mname(p,unusi(up[0]),prev)}です（${X.y[li]}年は${up[2]}%）。`;
  (o.r=o.r||[]).push([u,X.y[hi],v[0][hi],X.y[li],v[0][li],t]);nr++;}}
const cat={};for(const k in X.cat)cat[k]=X.y.map(y=>X.cat[k][y]||null);
for(const t of TP)t.e.forEach(x=>{let p=S0;for(const u of x.mv)p=p.play(unusi(u));});
fs.writeFileSync(W+'evo.json',JSON.stringify({y:X.y,n:X.n,cat,T:TP,P}));console.log('手書きの理由',hh,'局面',Object.keys(P).length,'理由',nr,fs.statSync(W+'evo.json').size);
for(const o of Object.values(P))for(const r of o.r||[])console.log(r.join(' | '));})();
