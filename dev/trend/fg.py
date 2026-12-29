import sqlite3,collections,sys,os,re,pickle
from multiprocessing import Pool
sys.path.insert(0,'/home/claude/li');from sen import *
B='/home/claude/fg/x/'+open('/home/claude/fg/year').read().strip()
PC=dict(FU=(1,0),KY=(2,0),KE=(3,0),GI=(4,0),KA=(5,0),HI=(6,0),KI=(7,0),OU=(8,0),TO=(1,1),NY=(2,1),NK=(3,1),NG=(4,1),UM=(5,1),RY=(6,1))
M=re.compile(r'^[+-](\d\d)(\d\d)([A-Z]{2})',re.M)
def one(p):
    try:t=open(p,errors='replace').read()
    except:return None
    a=re.search(r"^'black_rate:.*?:([\d.]+)",t,re.M);b=re.search(r"^'white_rate:.*?:([\d.]+)",t,re.M)
    s=re.search(r"^'summary:(\S+?):.*? (win|lose|draw):.*? (win|lose|draw)",t,re.M)
    na=re.search(r'^N\+(.*)',t,re.M);nb=re.search(r'^N-(.*)',t,re.M)
    if not na or not nb:return None
    na=na.group(1);nb=nb.group(1)
    mv=[];pr=set()
    for f,to,k in M.findall(t):
        T=(int(to[0])-1)*9+int(to[1])-1;pc,q=PC[k]
        if f=='00':mv.append((None,T,pc,0))
        else:F=(int(f[0])-1)*9+int(f[1])-1;mv.append((F,T,0,1 if q and F not in pr else 0));(pr.add(T) if q else pr.discard(T));pr.discard(F)
        if len(mv)>=60:break
    n=len(M.findall(t))
    if n<30 or not s:return None
    z=senkei([x for x in fix(mv)])
    if not z:return None
    w={'win':1,'lose':0,'draw':.5}[s.group(2)]
    return(p[len(B)+1:][:10],float(a.group(1))if a else 0,float(b.group(1))if b else 0,na,nb,w,n,z,mv[:40],s.group(1))
def fix(mv):return mv
if __name__=='__main__':
    L=[os.path.join(d,f)for d,_,F in os.walk(B)for f in F if f.endswith('.csa')]
    with Pool(8)as P:R=[x for x in P.imap_unordered(one,L,200)if x]
    pickle.dump(R,open('/home/claude/fg/r.pkl','wb'));print(len(L),len(R))
