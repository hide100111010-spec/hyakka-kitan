# 先手・後手それぞれの戦型を、最初の44手から判定する。mv: [(from|None, to, piece(1歩2香3桂4銀5角6飛7金8玉), promo, drop)]  マスは 0-80=(筋-1)*9+(段-1)
ST=[0]*81
for f in range(9):
    ST[f*9+6]=1;ST[f*9+2]=17;ST[f*9+8]=[2,3,4,7,8,7,4,3,2][f];ST[f*9+0]=ST[f*9+8]+16
ST[1*9+7]=6;ST[7*9+7]=5;ST[7*9+1]=22;ST[1*9+1]=21
IDS=['ai','kaku','shiken','sanken','kakko','ibi','naka','yagura','yoko','mukai']
def usi(s):
    if s[1]=='*':return(None,sq(s[2:4]),{'P':1,'L':2,'N':3,'S':4,'B':5,'R':6,'G':7}[s[0]],0)
    return(sq(s[:2]),sq(s[2:4]),0,s[-1]=='+')
def sq(x):return(int(x[0])-1)*9+ord(x[1])-97
def senkei(mv,N=44):
    b=ST[:];hb=[0,0];rk=[[],[]];ex=[0,0];pp=[0,0];yk=None;bx=None;lost=[None,None];S24=S32=S44=None
    n=min(len(mv),N)
    for i in range(n):
        fr,to,pc,pr=mv[i];u=i&1
        if fr is None:v=pc|u<<4
        else:
            v=b[fr]
            if not v or v>>4!=u:return None
            c=b[to];b[fr]=0
            if c and c>>4==u:return None
            if c:
                if (c&15)in(5,13) and lost[1-u] is None:lost[1-u]=i
                if (v&15)==6:
                    t=to if u==0 else 80-to
                    if (c&15)==1 and t==1*9+3:ex[u]=1            # 2四で歩を取る
                    if (c&15)==1 and t==2*9+3 and yk is None and i<34 and ex[u]:yk=i  # 3四飛
            if pr:v|=8
            if (v&15)==6:
                t=to if u==0 else 80-to
                if t%9>=6 and i<32:rk[u].append((i,t//9+1))
        b[to]=v
    o=[None,None];fu=[0,0]
    if None not in lost and abs(lost[0]-lost[1])<=3:bx=max(lost)
    for u in(0,1):
        L=[f for i,f in rk[u]];g=[f for f in L if f>=5]
        # いちばん長く居た筋を飛車の位置とする
        if g:
            ev=[(0,2)]+rk[u]+[(min(n,40),0)];d={}
            for a,z in zip(ev,ev[1:]):d[a[1]]=d.get(a[1],0)+z[0]-a[0]
            d.pop(2,None);f=max(d,key=d.get)
            last=[x for x in rk[u]][-1][1]
            if f>=5 and last>=5:
                fu[u]=1;o[u]={5:'naka',6:'shiken',7:'sanken',8:'mukai',9:'mukai'}[f]
                if bx is not None and bx<=24 and f in(5,6,8,7):o[u]='kakko'
    P=lambda u,f,r:b[(f-1)*9+r-1]if u==0 else(b[80-((f-1)*9+r-1)]^16 if b[80-((f-1)*9+r-1)] else 0)
    for u in(0,1):
        if o[u]:continue
        side=[f for i,f in rk[u]if f in(3,4)]
        if fu[1-u]:o[u]='ibi' if side and rk[u][-1][1]in(3,4) else 'ta';continue
        if yk is not None:o[u]='yoko';continue
        if side and rk[u][-1][1]in(3,4)and not(bx is not None and bx<=30):o[u]='ibi';continue
        if bx is not None and bx<=30 and not(ex[0]and ex[1]):o[u]='kaku';continue
        if ex[u]or ex[1-u]and P(u,7,6)!=1 or ex[0]and ex[1]:
            if not(P(u,6,6)==1):o[u]='ai';continue
        s77=P(u,7,7)==4;s67=P(u,6,7)==4;g67=P(u,6,7)==7;p66=P(u,6,6)==1
        if P(u,7,8)==8 or P(u,3,8)==8:o[u]='ibi' if P(u,3,8)==8 else 'yagura' if s77 else None
        elif s77 and P(u,7,6)==1:o[u]='yagura'
        elif s67 and p66:o[u]='ibi'
        else:o[u]=None
    return o,fu
