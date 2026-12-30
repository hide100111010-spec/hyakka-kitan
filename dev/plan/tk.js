// 対策が出て指されなくなった手を、数字で厳しく選び直す
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const{jhash}=require(W+'jis.js');const J=JSON.parse(fs.readFileSync(W+'jdb.json')),pk=p=>p.sfen().replace(/ \d+$/,'');
// 局面を手順からたどる（初手から幅優先）
const seen=new Map(),Q=[[Pos.sfen(START),[]]],R=[];seen.set(jhash(pk(Q[0][0])),1);
while(Q.length){const[p,mv]=Q.shift(),n=J.P[jhash(pk(p))];if(!n)continue;for(const m of n.m){const u=unusi(m[0]),q=p.play(u),h=jhash(pk(q)),c=J.P[h];if(c&&!seen.has(h)&&mv.length<60){seen.set(h,1);Q.push([q,[...mv,m[0]]]);}
 const sh=n.n.map((g,i)=>g>=20?m[1][i]/g:null);let L=-1,hi=-1;sh.forEach((v,i)=>{if(v==null)return;L=i;if(hi<0||v>sh[hi])hi=i;});if(L<=hi||hi<0||sh[hi]<.2||m[1][hi]<12||sh[L]>.12||!c)continue;
 const be=Math.max(...n.m.map(x=>x[5]??-1)),ev=m[5];let best=null;const sm=(a,f)=>a.reduce((s,v,i)=>f(i)?s+v:s,0);
 for(let Y=1;Y<6;Y++){/* Y年以降を「後」とする */const nb=sm(c.n,i=>i<Y),na=sm(c.n,i=>i>=Y);if(nb<12||na<10)continue;for(const r of c.m){const b=sm(r[1],i=>i<Y)/nb,a=sm(r[1],i=>i>=Y)/na,k=sm(r[1],i=>i>=Y);if(k<8||a<.2||a-b<.12)continue;let w=0,g=0;r[2].forEach((v,i)=>{if(v!=null&&i>=Y){w+=v*r[1][i];g+=r[1][i];}});if(g<8)continue;w/=g;/* 対策の前、この手を指した側の勝率 */let w0=0,g0=0;m[2].forEach((v,i)=>{if(v!=null&&i<Y){w0+=v*m[1][i];g0+=m[1][i];}});if(!g0)continue;w0/=g0;const sc=w-(100-w0);if(w<54||sc<6)continue;if(!best||w+g/20>best.w+best.g/20)best={r:r[0],Y:J.y[Y],b,a,w,g,w0};}}
 if(best)R.push({mv:mv.join(' '),m:m[0],pk:sh[hi],cu:sh[L],y0:J.y[hi],ev,be,...best,old:m[8]||''});}}
console.log(seen.size,'候補',R.length,'エンジンも損と見る(2%以上)',R.filter(x=>x.ev!=null&&x.be-x.ev>=2).length,'旧対策との重なり',R.filter(x=>x.old=='対策').length);
fs.writeFileSync('tk.json',JSON.stringify(R));for(const x of R.slice(0,14))console.log(x.mv.split(' ').length+1+'手目',x.m,(x.pk*100|0)+'%→'+(x.cu*100|0)+'%',x.Y,'対策',x.r,`${x.b*100|0}→${x.a*100|0}%`,'対策側勝率',x.w|0,'n',x.g,'前の勝率',x.w0|0,'評価',x.ev,'/',x.be);
