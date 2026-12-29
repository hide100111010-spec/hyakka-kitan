# 全対局を、対局者名とレートつきで取り出す（レート2000以上どうし、差500以内、手順は76手まで）
import sys,re,glob,pickle;sys.path[:0]=['/home/claude/net/trend','/home/claude/li']
from multiprocessing import Pool
import jo
def one(p):
    try:t=open(p,errors='replace').read()
    except:return None
    a=re.search(r"^'black_rate:.*?:([\d.]+)",t,re.M);b=re.search(r"^'white_rate:.*?:([\d.]+)",t,re.M);s=re.search(r"^'summary:(\S+?):.*? (win|lose|draw):",t,re.M)
    if not(a and b and s):return None
    a,b=float(a[1]),float(b[1])
    if abs(a-b)>500 or min(a,b)<2400:return None
    A=jo.M.findall(t)
    if len(A)<50:return None
    n=[re.search(r'^N%s(.*)'%c,t,re.M)for c in(r'\+','-')];mv=[];pr=set()
    for f,to,k in A[:76]:
        T=(int(to[0])-1)*9+int(to[1])-1;pc,q=jo.PC[k]
        if f=='00':mv.append((None,T,pc,0))
        else:F=(int(f[0])-1)*9+int(f[1])-1;mv.append((F,T,0,1 if q and F not in pr else 0));(pr.add if q else pr.discard)(T);pr.discard(F)
    return(n[0][1]if n[0]else'?',n[1][1]if n[1]else'?',a,b,{'win':1,'lose':0,'draw':.5}[s[2]],mv)
if __name__=='__main__':
    y=sys.argv[1]
    with Pool(2)as P:R=[x for x in P.imap_unordered(one,glob.glob(f'x/{y}/**/*.csa',recursive=True)or glob.glob('x/**/*.csa',recursive=True),200)if x]
    pickle.dump(R,open(f'a{y}.pkl','wb'));print(y,len(R),flush=True)
