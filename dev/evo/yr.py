# 年ごとに、その年の上位のAI同士の対局から、手順・戦型・勝敗を取り出す
import sys,re,glob,pickle,os;sys.path[:0]=['/home/claude/net/trend','/home/claude/li']
from multiprocessing import Pool
import jo
def one(p):
    try:t=open(p,errors='replace').read()
    except:return None
    a=re.search(r"^'black_rate:.*?:([\d.]+)",t,re.M);b=re.search(r"^'white_rate:.*?:([\d.]+)",t,re.M);s=re.search(r"^'summary:(\S+?):.*? (win|lose|draw):",t,re.M)
    if not(a and b and s):return None
    a,b=float(a[1]),float(b[1])
    if abs(a-b)>300:return None
    A=jo.M.findall(t)
    if len(A)<50:return None
    mv=[];pr=set()
    for f,to,k in A[:46]:
        T=(int(to[0])-1)*9+int(to[1])-1;pc,q=jo.PC[k]
        if f=='00':mv.append((None,T,pc,0))
        else:F=(int(f[0])-1)*9+int(f[1])-1;mv.append((F,T,0,1 if q and F not in pr else 0));(pr.add if q else pr.discard)(T);pr.discard(F)
    z=jo.senkei(mv[:44])
    return None if not z else (min(a,b),{'win':1,'lose':0,'draw':.5}[s[2]],z,mv)
if __name__=='__main__':
    y=sys.argv[1];L=glob.glob(f'/home/claude/evo/x/{y}/**/*.csa',recursive=True)
    with Pool(2)as P:R=[x for x in P.imap_unordered(one,L,200)if x]
    R.sort(key=lambda x:-x[0]);k=max(3000,int(len(R)*.35));R=R[:k];pickle.dump(R,open(f'r{y}.pkl','wb'));print(y,len(L),'使う局数',len(R),'最低レート',R[-1][0],flush=True)
