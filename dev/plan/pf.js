// 狙いの一貫性: 自分の直前の数手とのつながりを、手ごとの数値にする。アプリと測定で同じ物を使う
function planCtx(P,mv,c){// 直近6手の自分の手: 行き先と、敵陣・敵駒への利き
 const H=[],n=mv.length;let k=0;for(let i=n-2;i>=0&&k<6;i-=2,k++){const p=P[i],m=mv[i],q=P[i+1],to=TO(m),aim=new Set();for(const s of q.reach(to)){const x=q.b[s],r=c?8-s%9:s%9;if(x?C(x)!=c&&T(x)!=8:r<4)aim.add(s);}H.push({to,fr:DROP(m)?-1:FR(m),b:base(p.piece(m)),aim,cap:!!p.b[to],r:c?8-to%9:to%9});}return H;}
function planF(p,m,H){const u=p.s,to=TO(m),fr=DROP(m)?-1:FR(m),b=base(p.piece(m)),q=p.play(m),R=new Set(q.reach(to)),f=[0,0,0,0,0,0,0];if(!H.length)return f;
 const D=(a,b)=>Math.max(Math.abs((a/9|0)-(b/9|0)),Math.abs(a%9-b%9)*.7);
 // 0:直前と同じ駒 1:2〜3手前と同じ駒を続けて使う 2:近い場所(2〜6手前) 3:同じ狙い 4:元の場所へ戻る 5:狙っていた所へ行く 6:直前の近く
 if(fr>=0){let at=fr;for(let k=0;k<H.length;k++){if(H[k].to==at){if(k==0)f[0]=1;else if(k<3)f[1]=1;if(H[k].fr==to&&k<4)f[4]=1;break;}}}
 let w=1,s=0;for(let k=0;k<H.length;k++){const h=H[k],e=Math.exp(-D(to,h.to)/1.5);if(k==0)f[6]=e;else{f[2]+=w*e;s+=w;}let ov=0;for(const x of h.aim){if(R.has(x))ov=1;}f[3]+=w*ov;if(h.aim.has(to))f[5]+=w;w*=.75;}if(s)f[2]/=s;f[3]/=2;f[5]/=2;return f;}
if(typeof module!='undefined')module.exports={planCtx,planF};
