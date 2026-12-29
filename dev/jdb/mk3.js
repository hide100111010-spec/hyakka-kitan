// tree.json と ev*.json から、アプリ用の jdb.json を作る。減った手には、理由と「盤で見る手順」を付ける
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'),require(W+'explain.js'),require(W+'yomi.js'),require(W+'jis.js'));
const P=JSON.parse(fs.readFileSync('tree.json')),V=Object.assign({},...[0,1].map(i=>JSON.parse(fs.readFileSync(`ev${i}.json`))));fs.writeFileSync('evc.json',JSON.stringify(V));
const Y=[2016,2018,2020,2022,2024,2026],S0=Pos.sfen(START),key=p=>jhash(p.sfen().replace(/ \d+$/,'')),HY=JSON.parse(fs.readFileSync('/home/claude/evo/why.json')),X=JSON.parse(fs.readFileSync('/home/claude/evo/evo.json'));
const hy={};for(const id in X.br)for(const b of X.br[id])for(const u in b.m){const t=HY[[id,b.k+1,u].join(',')];if(t)hy[b.h+u]=t;}
const sh=(p,m)=>p.n.map((n,i)=>n>=20?m[1][i]/n:null),lastI=a=>{for(let i=5;i>=0;i--)if(a[i]!=null)return i;return-1;},w2=(m,i)=>m[2][i];
const AV=JSON.parse(fs.readFileSync('av.json')),av=(g,i)=>g?100-AV[i]:AV[i];const O={},hot=[];let nr=0,kinds={};
for(const[h,p]of Object.entries(P)){const pre=p.pre.map(unusi);let q=S0;for(const m of pre)q=q.play(m);const prev=pre.at(-1)??null,rows=[];const evs=p.m.map(m=>V[h+m[0]]?.[0]??null),bv=Math.max(...evs.filter(x=>x!=null));
 p.m.forEach((m,j)=>{const a=sh(p,m),L=lastI(a),r=[m[0],m[1],m[2],m[3],m[4],evs[j]];rows.push(r);if(L<1)return;let hi=0;a.forEach((x,i)=>{if(x!=null&&(a[hi]==null||x>a[hi]))hi=i;});const pk=a[hi],cu=a[L];if(!(pk>=.2&&hi<L&&(cu<=.1||pk-cu>=.3)&&m[1][hi]>=12))return;
  // 理由を探す
  const mv=unusi(m[0]),nm=mname(q,mv,prev),q1=q.play(mv),C=P[key(q1)],los=evs[j]!=null?bv-evs[j]:0;let t='',ln=[],kd='';
  const w0=w2(m,hi),wl=[...Array(6).keys()].filter(i=>i>hi&&w2(m,i)!=null).map(i=>[i,w2(m,i)]).pop();
  if(C){// 相手の対策: その手のあとで増えて、よく勝っている応手
   let bst=null;for(const c of C.m){const b=sh(C,c),cn=c[1].reduce((x,y)=>x+y,0);if(cn<15)continue;let win=0,wn=0,ex=0;for(let i=0;i<6;i++)if(c[2][i]!=null){win+=c[2][i]*c[1][i];ex+=av(q1.s,i)*c[1][i];wn+=c[1][i];}if(!wn)continue;win/=wn;ex/=wn;const e=b[hi]??0,l=lastI(b),up=Math.max(...b.map((x,i)=>i>hi&&x!=null?x:0))-e;const base=C.m.reduce((s,z)=>{for(let i=0;i<6;i++)if(z[2][i]!=null){s[0]+=z[2][i]*z[1][i];s[1]+=z[1][i];}return s;},[0,0]);const sc=up*100+(win-base[0]/base[1])*2;if(up>=.2&&win-ex>=5&&(!bst||sc>bst.sc))bst={c,up,win,ex,sc,fi:b.findIndex((x,i)=>i>hi&&x!=null&&x>=e+.2*.8),wn};}
   if(bst&&bst.fi>0){const cm=unusi(bst.c[0]);t=`${nm}に対して、${Y[bst.fi]}年ごろから${mname(q1,cm,mv)}という対策が増えました。この対策を指した側の勝率は${Math.round(bst.win)}%で、${q1.s?'後手':'先手'}の平均（${Math.round(bst.ex)}%）を上回っています。`;ln=[m[0],bst.c[0],...(V[key(q1)+bst.c[0]]?.[1]||'').split(' ').filter(Boolean).slice(0,6)];kd='対策';}}
  if(!t&&los>=5){const pv=(V[h+m[0]]?.[1]||'').split(' ').filter(Boolean),bj=evs.indexOf(bv),bm=unusi(p.m[bj][0]);t=`${lineNames(q1,pv.map(unusi),1,mv)[0]||'最善の応手'}と応じられると、${mname(q,bm,prev)}より勝率が約${los}%低くなるとわかりました。`;ln=[m[0],...pv.slice(0,7)];kd='損';}
  if(hy[h+m[0]]){t=hy[h+m[0]]+(kd=='対策'?t:'');if(!kd)kd='手筋';}
  if(!t&&w0!=null&&wl&&(w0-av(q.s,hi))-(wl[1]-av(q.s,wl[0]))>=8&&w0-wl[1]>=6){t=`この手を選んだ側の勝率が、${Y[hi]}年の${w0}%から${Y[wl[0]]}年は${wl[1]}%まで下がりました（${q.s?'後手':'先手'}の平均は${av(q.s,wl[0])}%）。`;kd='勝率';}
  if(!t){t='損な手ではありません。いま指しても大丈夫です。';kd='流行';}
  const up=p.m.filter(z=>z!==m).map(z=>[z,(sh(p,z)[L]??0)-(sh(p,z)[hi]??0),sh(p,z)[L]]).sort((x,y)=>y[1]-x[1])[0];if(up&&up[1]>.05){t+=`代わりに${mname(q,unusi(up[0][0]),prev)}が増えました${kd=='流行'&&evs[j]!=null&&evs[p.m.indexOf(up[0])]!=null?`（エンジンの評価は${evs[j]}%と${evs[p.m.indexOf(up[0])]}%で、大きな差はありません）`:''}。`;}
  if(!ln.length){ln=[m[0],...(V[h+m[0]]?.[1]||'').split(' ').filter(Boolean).slice(0,7)];}
  r.push(t,ln.join(' '),kd);nr++;kinds[kd]=(kinds[kd]||0)+1;const wt=(pk-cu)*Math.log(p.n[hi]+p.n[L])*(kd=='流行'?.45:kd=='対策'?1.5:kd=='損'?1.2:1);hot.push([wt,p.pre.length,h,p.pre.concat(m[0]).join(' '),Y[hi],Math.round(pk*100),Y[L],Math.round(cu*100),kd]);});
 O[h]={n:p.n,h:p.h,m:rows};}
// 新しく現れた手
const nw=[];for(const[h,p]of Object.entries(P))for(const m of p.m){const a=sh(p,m),L=lastI(a);if(L<4||p.n[L]<40)continue;const old=a.slice(0,L).filter(x=>x!=null);if(old.length<2)continue;const mx=Math.max(...old);if(a[L]>=.3&&mx<=.08)nw.push([a[L]*Math.log(p.n[L]),h,p.pre.concat(m[0]).join(' '),Y[L],Math.round(a[L]*100),Math.round(mx*100)]);}
const uniq=(L,i)=>{const s=[];return L.sort((a,b)=>b[0]-a[0]).filter(x=>{const u=x[i];if(s.filter(z=>z.slice(0,Math.min(z.length,u.length)*.7|0)==u.slice(0,Math.min(z.length,u.length)*.7|0)).length>=2)return false;s.push(u);return true;});};
const J={av:AV,d:'2026-12-29',y:Y,g:X.n,hg:23578,P:O,hot:uniq(hot,3).slice(0,24).map(x=>x.slice(3)),nw:uniq(nw,2).slice(0,16).map(x=>x.slice(2))};
fs.writeFileSync(W+'jdb.json',JSON.stringify(J));console.log('局面',Object.keys(O).length,'理由',nr,kinds,fs.statSync(W+'jdb.json').size);for(const x of J.hot)console.log(x.join(' | '));console.log('新');for(const x of J.nw)console.log(x.join(' | '));
