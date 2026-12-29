// 見つけた局面を選別し、難しさ・分類・解説を付けて jissen.json と jkai.json を作る
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'),require(W+'explain.js'),require(W+'yomi.js'));const{makeEngine}=require(W+'eng.js'),{makeHum}=require(W+'hum.js'),{tesuOf}=require(W+'tesu.js');
const part=+process.argv[2]||0,mod=+process.argv[3]||1,dbg=process.argv[4]=='dbg',lim=dbg?60:1e9;
(async()=>{const E=await makeEngine(fs.readFileSync('/tmp/keep/engine.wasm'),fs.readFileSync('/tmp/keep/nn.bin')),J=JSON.parse(fs.readFileSync(W+'hum.json')),wb=(()=>{for(const f of['/home/claude/hum/hum.wasm'])return fs.readFileSync(f);})(),H=await makeHum(wb,J);
const BK=process.env.BK,F=BK?['bkq.txt']:['o0.txt','o1.txt'];const rows=F.flatMap(f=>fs.existsSync(f)?fs.readFileSync(f,'utf8').trim().split('\n').map(l=>l.split('|')).filter(a=>a.length==13):[]);const KT=k=>/両取り|割り打ち|ふんどし|王手飛車|十字|田楽/.test(k)?'fork':/詰めろ|寄せ|退路/.test(k)?'yose':/受け|底歩|囲い/.test(k)?'uke':/の歩|垂れ歩|突き捨て|端攻め|と金/.test(k)?'fu':/捨て|切り/.test(k)?'sute':'yomi';const seen=new Set(),out=[],why={};const no=k=>{why[k]=(why[k]||0)+1;};let n=0;
const GR=[500,800,1100,1400,1700,2000,2300,2600];
for(const[i,a]of rows.entries()){if(i%mod!=part||n>=lim)continue;n++;const[s,b,w,pv,rp,ply,R,q1,q2,qa,sv,cap,sac]=a;if(seen.has(s))continue;seen.add(s);
 const p=Pos.sfen(s),m=unusi(b),bad=w=='-'?null:unusi(w),prev=pv=='-'?null:unusi(pv);E.set(p);const L=E.legal();if(!L.includes(m))continue;
 const fm=Array(+ply).fill(0);if(prev!=null)fm[fm.length-1]=prev;const pr=GR.map(r=>{const P=H.prob(p,L,fm,r);return[P[L.indexOf(m)],P[L.indexOf(bad)]||0];});
 // 棋力が上がるほど選べる手か。初級者でも半分以上が指せる手は、易しすぎるので使わない
 const P1=pr.map(x=>x[0]),ph=(P1[2]+P1[3])/2,cp=p.b[TO(m)];if(BK&&ph>.9){no('易しい');continue;}if(!BK){if(ph>.5){no('易しい');continue;}if(ph<.05){no('人には難しすぎる');continue;}if(cp&&(prev!=null&&TO(prev)==TO(m)||!p.play(m).attackers(TO(m),1).length)&&+sv<=2){no('取るだけ');continue;}}
 // 難しさ: 人が選びにくい手ほど、読みが深くないと見つからない手ほど高くする
 const r=Math.round(Math.max(250,Math.min(2700,1150-330*Math.log(ph/(1-ph)+1e-3)+(+sv)*110-(BK?250:150)))/10)*10;
 const d=deepFacts(E,p,[],m,YM.must(p,m),160000);if(!d||!d.R.length){no('読めず');continue;}if(d.A&&d.A[0]&&d.A[0].m!=m&&wp(d.A[0].sc)-wp(d.A.find(x=>x.m==m)?.sc??-9999)>.03){no('最善が変わる');continue;}
 const dq=wp(d.A?.find(x=>x.m==m)?.sc??d.A?.[0]?.sc??0);if(d.A&&Math.abs(dq-q1)>.18){no('評価が揺れる');continue;}const Y=YM.text(p,d,prev);if(!Y||!Y.V.length||!BK&&!(Y.eye.length||Y.aim)){no('解説が薄い');continue;}
 if(BK&&d.A?.[1]&&wp(d.A[0].sc)-wp(d.A[1].sc)<.03){no('正解が2つ以上');continue;}
 if(bad!=null){E.set(p);E.e.push(bad);}const rl=bad==null?null:E.go(160000,1)[0];let al=bad==null?{w:9,s:''}:null;if(bad!=null)try{al=YM.alt(p,m,prev,{m:bad,sc:-rl.sc,pv:[bad,...rl.pv]},null);}catch(e){}if(!al||al.w<(BK?1:4)){no('悪い理由が言えない');continue;}
 const te=tesuOf(p,m),np=p.clone();np.s^=1;E.set(p);const thr=E.nul(50000)[0]||null;const x=E.facts(p,[m],0,60000),ms=merits(p,m,[m,...(d.R[0].pv?[d.R[0].r,...d.R[0].pv]:[])],{thr:x.F.thr,sc:x.A0[0].sc,mateNext:x.F.nextMate,prev,pcap:0,nullPos:np,sc0:x.A0[0].sc,ph:1});
 const k=te[0]||{threat:'受け',hang:'受け',matein:'受け',king:'囲い・玉の整備',gain:'駒得',forkmiss:'両取り',matemiss:'詰めろ',promo:'成り込み',chance:'仕掛け',slow:'駒の活用',slowend:'王手',trade:'駒の交換'}[ms[0]?.k]||'大局観';
 const Z=Y.V.map(v=>({k:v.k,a:v.a,b:v.b,res:v.res,also:v.also}));out.push({p:{s,m:[b],r,t:KT(k),k,w:bad==null?'':w,pv:prev==null?'':pv,n:+ply,R:+R,q:[+q1,+qa],h:Math.round(ph*100),i:+i,al:al.s},Y:{...Y,V:Z}});
 if(dbg)console.log(`${ply}手 R${R} ${s}\n  正解 ${Y.nm} 難${r} ${k} 見込み${Math.round(ph*100)}% 勝率${q1}→${qa} 段階${sv}\n  ${al.s}\n  ${Y.eye.join('')} ${Y.aim} | ${Y.V.map(v=>v.a+'→'+v.b+v.res).join(' / ')}`);}
fs.writeFileSync(`${BK?'b':'f'}${part}.json`,JSON.stringify(out));console.log(n,out.length,why);})();
