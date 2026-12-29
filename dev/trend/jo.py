# floodgate の棋譜から、強いAI同士の「今の手順」を取り出し、アプリの定跡と比べる
# 使い方: python3 jo.py <アプリのフォルダ> [日数=120]   （先に fg/x/<年> へ棋譜を展開しておく）
# 出力: /home/claude/fg/jo.json … nt: 既存の定跡で、今のAIが別の手を選ぶ所 / new: まだ無い本筋の候補
import re,os,sys,json,collections,datetime,glob
from multiprocessing import Pool
sys.path[:0]=['/home/claude/li','/home/claude/fg',os.path.dirname(os.path.abspath(__file__))]
from sen import ST,senkei,usi as u2
APP=sys.argv[1] if len(sys.argv)>1 else '/home/claude/shogi/web';DAYS=next((int(a) for a in sys.argv[2:] if a.isdigit()),120);RT=3700;N=50
PC=dict(FU=(1,0),KY=(2,0),KE=(3,0),GI=(4,0),KA=(5,0),HI=(6,0),KI=(7,0),OU=(8,0),TO=(1,1),NY=(2,1),NK=(3,1),NG=(4,1),UM=(5,1),RY=(6,1))
M=re.compile(r'^[+-](\d\d)(\d\d)([A-Z]{2})',re.M)
def usi(m):
    q=lambda s:str(s//9+1)+'abcdefghi'[s%9];return'?PLNSBRG'[m[2]]+'*'+q(m[1]) if m[0] is None else q(m[0])+q(m[1])+('+' if m[3] else '')
def step(b,h,u,m):
    f,t,pc,pr=m
    if f is None:h[u][pc]-=1;b[t]=pc|u<<4
    else:
        v=b[f];c=b[t];b[f]=0
        if c:k=c&15;h[u][k-8 if k>8 else k]+=1
        b[t]=(v+8 if pr else v)
def key(b,h,u):return bytes(b)+bytes(h[0])+bytes(h[1])+bytes([u])
def one(p):
    try:t=open(p,errors='replace').read()
    except:return None
    a=re.search(r"^'black_rate:.*?:([\d.]+)",t,re.M);b=re.search(r"^'white_rate:.*?:([\d.]+)",t,re.M);s=re.search(r"^'summary:(\S+?):.*? (win|lose|draw):",t,re.M);d=re.search(r'/(\d{4})/(\d\d)/(\d\d)/',p)
    if not(a and b and s and d)or min(float(a[1]),float(b[1]))<RT or abs(float(a[1])-float(b[1]))>300:return None
    mv=[];pr=set();A=M.findall(t)
    if len(A)<50:return None
    for f,to,k in A[:N]:
        T=(int(to[0])-1)*9+int(to[1])-1;pc,q=PC[k]
        if f=='00':mv.append((None,T,pc,0))
        else:F=(int(f[0])-1)*9+int(f[1])-1;mv.append((F,T,0,1 if q and F not in pr else 0));(pr.add if q else pr.discard)(T);pr.discard(F)
    z=senkei(mv[:44])
    if not z:return None
    n=[re.search(r'^N%s(.*)'%c,t,re.M)for c in(r'\+','-')]
    return datetime.date(*map(int,d.groups())).toordinal(),{'win':1,'lose':0,'draw':.5}[s[2]],z,mv,tuple(x[1]if x else''for x in n)
def cat(z):
    a,b=z[0];f=z[1]
    if f[0]and f[1]:return'相振り飛車'
    if f[0]:return'先手'+{'shiken':'四間飛車','sanken':'三間飛車','naka':'中飛車','mukai':'向かい飛車','kakko':'角交換振り飛車'}[a]
    if f[1]:return'後手'+{'shiken':'四間飛車','sanken':'三間飛車','naka':'中飛車','mukai':'向かい飛車','kakko':'角交換振り飛車'}[b]
    for k,n in(('yoko','横歩取り'),('kaku','角換わり'),('ai','相掛かり'),('ibi','雁木・右玉など'),('yagura','矢倉')):
        if k in(a,b):return n
    return'その他'
# 「最新の定跡で指すAI」（天宮ミライ）が使う手順。直近の強いAIの対局で8局以上あった局面だけを、局面の番号→[手,重み,…] で書き出す
def sfen(b,h,u):
    o=[]
    for r in range(9):
        e=0;x=''
        for f in range(8,-1,-1):
            p=b[f*9+r]
            if not p:e+=1;continue
            if e:x+=str(e);e=0
            t=p&15;c='?PLNSBRGK'[t-8 if t>8 else t];x+=('+'if t>8 else'')+(c.lower()if p>>4 else c)
        o.append(x+(str(e)if e else''))
    H=''.join((str(h[w][t])if h[w][t]>1 else'')+(c.lower()if w else c)for w in(0,1)for t,c in((6,'R'),(5,'B'),(7,'G'),(4,'S'),(3,'N'),(2,'L'),(1,'P'))if h[w][t])
    return'/'.join(o)+' '+'bw'[u]+' '+(H or'-')
def b36(n):
    s=''
    while 1:
        n,r=divmod(n,36);s='0123456789abcdefghijklmnopqrstuvwxyz'[r]+s
        if not n:return s
def jhash(s):
    a,e=0x811c9dc5,5381
    for c in s.encode():a=((a^c)*0x1000193)&0xffffffff;e=((e*33)&0xffffffff)^c
    return b36(a)+'.'+b36(e)
def saishin(S,d,fn,cut=8,ply=44):
    P={};A=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0.]))
    for g in S:
        b=ST[:];h=[[0]*9,[0]*9]
        for i,m in enumerate(g[3][:ply]):
            k=key(b,h,i&1)
            if k not in P:P[k]=sfen(b,h,i&1)
            a=A[k][m];a[0]+=1;a[1]+=g[1]if i%2==0 else 1-g[1];step(b,h,i&1,m)
    K={}
    for k,a in A.items():
        n=sum(x[0]for x in a.values())
        if n<cut:continue
        W=max((x[1]+1)/(x[0]+2)for x in a.values()if x[0]>=max(4,n*.1))if any(x[0]>=max(4,n*.1)for x in a.values())else 0
        o=[(m,x[0]*max(0,1+4*((x[1]+1)/(x[0]+2)-W)))for m,x in a.items()if x[0]>=max(4,n*.1)];o=sorted((x for x in o if x[1]>0),key=lambda x:-x[1])[:4]
        if o:K[jhash(P[k])]=[v for m,w in o for v in(usi(m),max(1,round(100*w/sum(x[1]for x in o))))]
    json.dump(dict(d=d,n=len(S),k=K),open(fn,'w'),separators=(',',':'));print('最新の手順',len(K),'局面')
def main():
    L=glob.glob('/home/claude/fg/x/20*/**/*.csa',recursive=True)
    with Pool(4)as P:R=[x for x in P.imap_unordered(one,L,200)if x]
    last=max(x[0]for x in R);S=[x for x in R if x[0]>last-DAYS];Q=[x for x in R if x[0]<=last-DAYS];print('強いAIの対局',len(R),'直近%d日'%DAYS,len(S))
    D=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0.,set()]));C=collections.defaultdict(list)
    for g in S:
        b=ST[:];h=[[0]*9,[0]*9];C[cat(g[2])].append(g)
        for i,m in enumerate(g[3]):
            a=D[key(b,h,i&1)][m];a[0]+=1;a[1]+=g[1]if i%2==0 else 1-g[1];a[2].add(g[4][i&1]);step(b,h,i&1,m)
    J=json.load(open(APP+'/joseki.json'));T=json.load(open(APP+'/trend.json'));ALL=J+(T.get('add')or[])
    nt={}
    for c in ALL:
        b=ST[:];h=[[0]*9,[0]*9];hit=0
        for k,s in enumerate(c['mv']):
            m=u2(s);a=D.get(key(b,h,k&1))
            if a:
                n=sum(x[0]for x in a.values());hit=k
                t=max(a,key=lambda x:a[x][0]);bk=a.get(m,[0,0,set()]);tp=a[t]
                if k&1==c['s'] and k>=6 and n>=30 and t!=m and bk[0]/n<.10 and tp[0]/n>=.35 and len(tp[2])>=3:
                    nt[c['id']]=dict(k=k,b=s,m=usi(t),n=n,p=round(100*tp[0]/n),q=round(100*bk[0]/n),w=round(100*tp[1]/tp[0]));break
            step(b,h,k&1,m)
        print(c['id'],c['t'],'今のAIと同じ局面が続く手数',hit,'別の手:',nt.get(c['id']))
    # 本筋: その戦型で、いちばん多く指された手をたどる。先手・後手それぞれの相手の数も見る
    pos={}
    for c in ALL:
        b=ST[:];h=[[0]*9,[0]*9]
        for k,s in enumerate(c['mv']):step(b,h,k&1,u2(s));pos[key(b,h,1-(k&1))]=(c['id'],k+1)
    new=[]
    tot=len(S);tq=max(1,len(Q));old=collections.Counter(cat(g[2])for g in Q)
    for name,G in sorted(C.items(),key=lambda x:-len(x[1])):
        if len(G)<60 or name in('その他','相振り飛車'):continue
        E=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0.,set()]))
        for g in G:
            b=ST[:];h=[[0]*9,[0]*9]
            for i,m in enumerate(g[3]):a=E[key(b,h,i&1)][m];a[0]+=1;a[1]+=g[1]if i%2==0 else 1-g[1];a[2].add(g[4][i&1]);step(b,h,i&1,m)
        b=ST[:];h=[[0]*9,[0]*9];mv=[];st=[];same=None
        while len(mv)<46:
            a=E.get(key(b,h,len(mv)&1))
            if not a:break
            n=sum(x[0]for x in a.values())
            if n<12:break
            o=sorted(a.items(),key=lambda x:-x[1][0]);m,x=o[0];alt=[dict(m=usi(p),p=round(100*y[0]/n),w=round(100*y[1]/y[0]))for p,y in o[1:3]if y[0]/n>=.12]
            mv.append(usi(m));st.append(dict(n=n,p=round(100*x[0]/n),w=round(100*x[1]/x[0]),e=len(x[2]),alt=alt));step(b,h,(len(mv)-1)&1,m)
            q=pos.get(key(b,h,len(mv)&1))
            if q:same=(q[0],len(mv))
        w=sum(g[1]for g in G)/len(G);new.append(dict(name=name,games=len(G),share=round(100*len(G)/tot,1),before=round(100*old[name]/tq,1),sente=round(100*w),same=same,mv=mv,st=st))
        print('\n■',name,len(G),'局 %.1f%%（前 %.1f%%） 先手勝率%d%% 既存の定跡と同じなのは'%(new[-1]['share'],new[-1]['before'],new[-1]['sente']),same);print(' '.join(f"{i+1}:{m}({s['p']}%/{s['w']}/{s['e']}種)"for i,(m,s)in enumerate(zip(mv,st))))
    json.dump(dict(until=datetime.date.fromordinal(last).isoformat(),games=tot,nt=nt,new=new),open('/home/claude/fg/jo.json','w'),ensure_ascii=False)
    if '--write' in sys.argv:
        T['nt']=nt;T['ju']=dict(d=datetime.date.fromordinal(last).isoformat(),n=tot,days=DAYS);json.dump(T,open(APP+'/trend.json','w'),ensure_ascii=False,separators=(',',':'));print('trend.json に書き込みました');saishin(S,T['ju']['d'],APP+'/saishin.json')
if __name__=='__main__':main()
