// 戦法・囲いの判定。盤は常に「自分が先手」の向きに直して見る。g(筋,段)で自分の駒、o(筋,段)で相手の駒
if(typeof module!='undefined')Object.assign(globalThis,require('./core.js'));
// 囲い: 必要な駒の位置。同じ系統(f)は上の段階(r)が出たら言い換える
const CASTLE=[
 ['片美濃囲い','K28 S38 G49',{no:'G58 G47',f:'mino',r:1}],['美濃囲い','K28 S38 G49 G58',{f:'mino',r:2}],['高美濃囲い','K28 S38 G49 G47',{f:'mino',r:3}],['銀冠','K28 S27 G38',{f:'mino',r:4}],['ダイヤモンド美濃','K28 S38 G49 G58 S47',{f:'mino',r:5}],['木村美濃','K28 S47 G38'],
 ['振り飛車穴熊','K19 L18 S28'],['振り飛車ミレニアム','K29 S28 N37'],['金無双','K38 S28 G48 G58'],
 ['矢倉囲い','K88 S77 G78 G67',{f:'yagura',r:2}],['銀矢倉','K88 S77 S67 G78',{f:'yagura',r:3}],['片矢倉','K78 S77 G68 G67',{}],['カニ囲い','K69 S68 G78 G58'],['矢倉早囲い','K78 S77 G68 G58'],
 ['居飛車穴熊','K99 L98 S88'],['松尾流穴熊','K99 L98 S88 S79 G78'],['居飛車ミレニアム','K89 S88 N77'],
 ['舟囲い','K78 G69 G58 S79 B88',{}],['エルモ囲い','K78 S68 G79'],['左美濃','K88 S78 G69'],['天守閣美濃','K87 S78 G69'],['居飛車銀冠','K88 S87 G78'],['箱入り娘','K78 S79 G69 G68'],
 ['雁木囲い','S67 G78 P66',{any:'S57 S47',no:'K88'}],['中住まい','K58 G78 G38'],['中原囲い','K69 S68 G59 G78'],['右玉','S47 N37',{any:'K48 K38 K28',rook:2,also:'R29'}],
 ['総矢倉','K88 S77 G78 G67 S57',{f:'yagura',r:4}],['菱矢倉','K88 S77 G78 G67 S66',{f:'yagura',r:5}],['銀立ち矢倉','K88 S76 G78 G67'],['土居矢倉','K78 S77 G67 G58'],['矢倉穴熊','K99 L98 S77 G67'],['菊水矢倉','K89 S88 G78 N77'],
 ['串カツ囲い','K98 S88 L99'],['米長玉','K98 S87 L99'],['ビッグ4','K99 L98 S88 S87 G78 G77'],['金美濃','K28 G38 S48'],['銀美濃','K28 S38 S58 G49'],['銀冠穴熊','K19 S27 G28'],['いちご囲い','K68 G78 G58'],['無敵囲い','K59 R58 S68 S48 G69 G49']
];
const PT={P:1,L:2,N:3,S:4,B:5,R:6,G:7,K:8};
const at=t=>[PT[t[0]],(+t[1]-1)*9+(+t[2]-1)];
const CP=CASTLE.map(([n,q,o={}])=>({n,q:q.split(' ').map(at),no:(o.no||'').split(' ').filter(Boolean).map(at),any:(o.any||'').split(' ').filter(Boolean).map(at),also:(o.also||'').split(' ').filter(Boolean).map(at),f:o.f,r:o.r||0}));
// 棋譜を順に見て、出現した戦法・囲いを [{i:手数, c:側, k:'戦法'|'囲い', n:名前}] で返す
function senpo(mv){const out=[],seen=[new Set(),new Set()],fam=[{},{}];let p=Pos.sfen(START);const swing=[null,null];const ex={trade:false,yoko:[0,0],drop45:[0,0]};let first=[null,null];let war=false;
 const add=(i,c,k,n)=>{if(seen[c].has(n))return;seen[c].add(n);out.push({i,c,k,n});};
 for(let i=0;i<mv.length;i++){const m=mv[i],c=p.s,cap=p.b[TO(m)],pt=p.piece(m),q=s=>c?80-s:s,to=q(TO(m)),fr=DROP(m)?-1:q(FR(m)),np=p.play(m);
  const V=x=>c?[...Array(81).keys()].map(s=>{const v=x.b[80-s];return v?v^16:0;}):x.b;const b=V(np);const g=(t,f,r)=>b[(f-1)*9+r-1]===t,o=(t,f,r)=>b[(f-1)*9+r-1]===(t|16);const has=([t,s])=>b[s]===t;
  const my=np.h[c],op=np.h[c^1],ply=i+1,rook=b.indexOf(6),rf=rook<0?0:fl(rook)+1,rr=rook<0?0:rook%9+1,orook=b.indexOf(22),of=orook<0?0:fl(orook)+1;
  const S=n=>{if(!war&&ply<=50)add(i,c,'戦法',n);};
  const sw0=swing[c],f1=fl(to)+1,r1=to%9+1,oh=(t,f,r)=>o(t,f,r);
  if(!first[c])first[c]=[pt,to];
  if(cap&&T(cap)==5&&ply<40)ex.trade=ex.trade||np.h[0][5]+np.h[1][5]>=1&&ply<40;
  const traded=my[5]>=1&&op[5]>=1&&!b.some(x=>T(x)==5||T(x)==13);
  // 飛車を振る戦法（28から振った最初の筋。相手の駒組み中に限る）
  if(pt==6&&!DROP(m)&&!cap&&to%9+1==8&&fr%9+1==8&&ply<=30){const f=fl(to)+1;if(f==9)S('九間飛車');if(f>=5&&f<9&&ply<=24&&!(f==5&&g(4,7,7))&&!['角換わり','相掛かり','横歩取り','相横歩取り','腰掛け銀'].some(n=>seen[c].has(n))){swing[c]=f;if(!g(1,2,7)&&ply>=9)S('陽動振り飛車');if(swing[c^1])S('相振り飛車');if(ply==1&&f==7)S('猫だまし戦法');if(ply==2&&f==7)S('2手目△3二飛戦法');const open=g(1,7,6)&&!g(1,6,6);
    if(f==5)S(c==1&&open&&(g(1,5,6)||g(1,5,5))&&ply<=14?'ゴキゲン中飛車':'中飛車');if(f==6)S(open&&traded?'角交換四間飛車':'四間飛車');if(f==7)S('三間飛車');if(f==8)S(traded?'ダイレクト向かい飛車':'向かい飛車');}
   else if(f==4&&!swing[c])ex['r4'+c]=1;else if(f==3&&!swing[c])S('袖飛車');else if(f==1&&!g(2,1,8)&&!g(2,1,7))S('一間飛車');}
  if(swing[c]==6&&traded&&ply<44&&rf==6&&!g(1,6,6))S('角交換四間飛車');
  if(!swing[c]&&rf==4&&rr==8&&g(1,4,5)&&(g(4,5,6)||g(4,4,7)))S('右四間飛車');
  if(swing[c]&&rf==7&&rr==6&&g(1,7,5))S(g(3,7,7)&&g(5,9,7)?'石田流本組み':'石田流');
  if(rf==7&&rr==8&&g(1,7,5)&&ply<=9)S('早石田');
  if(!swing[c]&&!swing[c^1]&&rf==2){ // 相居飛車
   if(!g(1,7,6)&&!o(1,3,4)&&!g(1,6,6)&&g(1,2,5)&&o(1,8,5)&&ply>=5&&ply<=14)S('相掛かり');
   if(traded&&ply<=34&&(o(1,8,5)||o(1,8,4))&&(g(1,2,6)||g(1,2,5))&&!ex.yoko[0]&&!ex.yoko[1])S('角換わり');}
  if(pt==6&&cap&&T(cap)==1&&to==at('R34')[1]&&ply<=30&&!swing[c^1]){ex.yoko[c]=1;S(c&&ex.yoko[0]?'相横歩取り':'横歩取り');}
  if(ex.yoko[c]&&rf==3&&rr==4&&g(1,3,6)&&ply<=40&&(g(3,3,7)||g(8,5,8)))S('青野流');
  if(!swing[c]&&rf<=4&&rf){
   if(pt==4&&!DROP(m)&&ply<=60){const f=fl(to)+1,r=to%9+1;if((f==2&&r==6||f==1&&r==5||f==2&&r==5)&&rf==2)S('棒銀');
     if(f==4&&r==6&&rf<=3&&(g(1,3,6)||g(1,3,5))){S(swing[c^1]==5?'超速銀':'早繰り銀');}
     if(f==5&&r==6&&g(1,5,7)&&!swing[c^1])S('腰掛け銀');}
   if(g(4,7,7)&&g(1,7,6)&&!traded&&!swing[c^1]&&g(5,8,8)+g(5,7,9)+g(5,6,8)&&ply<=30)S('矢倉');
   if(g(4,6,7)&&g(1,6,6)&&(g(4,5,7)||g(4,4,7)||g(4,4,8))&&!swing[c^1]&&ply<=44&&!g(4,7,7))S('雁木');
   if(swing[c^1]&&g(8,7,8)&&(pt==1&&(to==at('P35')[1]||to==at('P45')[1]))&&ply<=50)S('対振り急戦');}
  if(pt==3&&to==at('N65')[1]&&ply<=9&&g(1,7,6))S('鬼殺し');
  if(DROP(m)&&pt==5&&to==at('B45')[1]&&ply<=13)S('筋違い角');
  if(pt==5&&!DROP(m)&&to==at('B79')[1]&&first[c][0]==4&&first[c][1]==at('S68')[1]&&ply<=7)S('嬉野流');
  if(ply==2&&pt==1&&to==at('P66')[1])S('パックマン戦法');
  if(war)0;else{ // マイナー戦法
   const K=(f,r)=>g(8,f,r);
   // 動画投稿者が広めた戦法
   if(pt==5&&!DROP(m)&&to==at('B79')[1]&&g(4,7,8)&&g(1,7,7)&&K(5,9)&&ply<=12)S('メイドシステム');
   if(pt==6&&!DROP(m)&&f1==8&&r1==8&&seen[c].has('メイドシステム')&&ply<=36)S('メイド流向かい飛車');
   if(!swing[c]&&!swing[c^1]&&g(4,4,7)&&g(4,6,7)&&g(5,5,7)&&g(7,5,8)&&g(7,7,8)&&(K(6,8)||K(4,8)))S('Sugarシステム');
   if(!swing[c]&&swing[c^1]&&K(7,8)&&g(3,3,7)&&g(4,7,9)&&g(1,5,7)&&pt==1&&to==at('P45')[1]&&ply<=40)S('へなちょこ急戦');
   if(pt==3&&to==at('N65')[1]&&rf==7&&ply<=15&&g(1,7,5))S('新鬼殺し');
   if(pt==1&&f1==8&&r1==6&&!oh(1,8,5)&&!oh(1,8,4)&&g(5,8,8)&&g(1,7,6)&&rf==2&&ply<=5)S('角頭歩戦法');
   if(pt==6&&!DROP(m)&&!cap&&sw0==6&&f1==7&&r1==8&&ply<=26)S('4→3戦法');
   if(pt==6&&swing[c]==6&&(f1==6||f1==7)&&r1==6&&g(1,7,5)&&ply<=44)S('立石流四間飛車');
   if(swing[c]==6&&rf==6&&K(5,9)&&g(4,3,8)&&g(1,4,6)&&(g(1,1,5)||g(1,1,6))&&(g(3,3,7)||g(1,3,6))&&!swing[c^1]&&ply<=36)S('藤井システム');
   if(pt==6&&!DROP(m)&&r1==9&&fr%9+1==9&&f1>=7&&fl(fr)+1<=4)S('地下鉄飛車');
   if(swing[c]==5&&g(5,9,7)&&ply<=26)S('端角中飛車');
   if(rf==8&&rr==8&&g(7,7,7)&&swing[c]&&ply<=40)S('阪田流向かい飛車');
   if(swing[c]==5&&g(4,6,7)&&g(4,4,7)&&!swing[c^1])S('ツノ銀中飛車');
   if(g(4,6,7)&&g(4,4,7)&&g(3,7,7)&&g(3,3,7)&&rr==9)S('風車');
   if(rf==5&&rr==8&&g(4,7,7)&&g(1,6,6)&&!swing[c]&&!swing[c^1])S('矢倉中飛車');
   if(rf==5&&rr==8&&K(5,9)&&(g(4,5,6)||g(4,4,6)||g(4,6,6))&&g(1,5,5)&&ply<=30)S('原始中飛車');
   if(swing[c]==5&&K(9,9))S('中飛車左穴熊');
   if(swing[c]==7&&g(3,1,7)&&(g(1,1,5)||g(1,1,6)))S('トマホーク');
   if(swing[c]&&traded&&K(1,9)&&(rf==6||rf==8))S('レグスペ');
   if(pt==6&&!DROP(m)&&fr%9+1==6&&fl(fr)+1<=3&&f1>=6&&r1==6&&!swing[c])S('ひねり飛車');
   if(rf==1&&rr==8&&(g(2,1,7)||g(2,1,6))&&!swing[c])S('雀刺し');
   if(g(4,4,6)&&g(4,6,6)&&!swing[c])S('カニカニ銀');
   if(!swing[c]&&g(4,7,7)&&g(4,3,7)&&!swing[c^1]&&rf==2&&g(7,7,8)&&!g(1,3,7)&&!traded)S('矢倉3七銀戦法');
   if(!swing[c]&&g(4,7,7)&&g(5,4,6)&&oh(5,6,4)&&!traded)S('脇システム');
   if(ex.yoko[c]&&rf==3&&rr==4&&K(6,8)&&ply<=30)S('勇気流');
   if(c==1&&ex.yoko[0]&&rf==2&&rr==5&&ply<=36)S('横歩取り8五飛');
   if(c==1&&ex.yoko[0]&&DROP(m)&&pt==5&&f1==6&&r1==5&&ply<=24)S('横歩取り4五角');
   if(c==1&&pt==5&&cap&&T(cap)==5&&f1==2&&r1==2&&ply<=12&&!swing[0]&&!swing[1])ex.itte=1;if(c==1&&ex.itte&&!swing[0]&&!swing[1]&&(g(1,2,6)||g(1,2,5))&&g(4,8,8)&&ply<=24)S('一手損角換わり');
   if(ply==2&&pt==1&&f1==3&&r1==6&&g(1,7,7))S('2手目△7四歩戦法');
   if(!swing[c]&&traded&&!swing[c^1]&&pt==4&&!DROP(m)){if((f1==2&&r1==6||f1==1&&r1==5)&&rf==2)S('角換わり棒銀');if(f1==4&&r1==6&&(g(1,3,6)||g(1,3,5)))S(K(5,9)?'極限早繰り銀':'角換わり早繰り銀');}
   if(!swing[c]&&pt==4&&!DROP(m)&&f1==2&&r1==6&&rf==2&&K(5,9)&&ply<=16)S('原始棒銀');
   if(!swing[c]&&swing[c^1]){if(g(4,7,6)&&g(1,7,5))S('玉頭位取り');if(g(4,5,6)&&g(1,5,5))S('5筋位取り');if(pt==3&&!DROP(m)&&f1==4&&r1==5&&ply<=34)S('富沢キック（ポンポン桂）');if(g(5,7,9)&&g(1,7,7)&&g(8,7,8)&&ply<=24)S('飯島流引き角');}
  }
  if(ply>=7&&!war&&ply<=72&&[1,2,3,4,6,7,8].includes(pt)&&!DROP(m)){let hit=null;for(const x of CP){if(seen[c].has(x.n)||!x.q.every(has)||x.no.some(has)||(x.any.length&&!x.any.some(has))||!x.also.every(has)||!x.q.concat(x.any,x.also).some(z=>z[1]==to))continue;if(x.n=='銀美濃'&&!swing[c])continue;if(['金美濃','銀冠穴熊'].includes(x.n)&&!swing[c])continue;if(x.n=='いちご囲い'&&(swing[c]||swing[c^1]))continue;if(x.n=='雁木囲い'&&(swing[c]||swing[c^1]))continue;if(x.n=='中住まい'&&swing[c])continue;if((x.n=='舟囲い'||x.n=='エルモ囲い'||x.n=='箱入り娘')&&!swing[c^1])continue;if(x.f){if((fam[c][x.f]||0)>=x.r)continue;}
     if(!hit||x.q.length>hit.q.length||x.r>hit.r)hit=x;}
   if(hit){if(hit.f)fam[c][hit.f]=hit.r;add(i,c,'囲い',hit.n);}}
  // 金銀桂香飛の取り合い、成り駒が盤に残る、のどちらかで駒組みは終わり
  if(cap&&![1,5].includes(base(T(cap))))war=true;if(!war){const u=c^1;for(let s=0;s<81;s++){const x=np.b[s];if(x&&T(x)>8&&C(x)==u){war=true;break;}}}
  p=np;}
 return out;}
if(typeof module!='undefined')module.exports={senpo,CASTLE};
