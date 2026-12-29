import pickle,json,sys,random,collections
sys.path[:0]=['/home/claude/net/trend','/home/claude/li'];import jo
from form import g1,dec,CO
from rank import name
from multiprocessing import Pool
def key(c,K,G,S):
    q=lambda s:(int(s[0])-1)*9+int(s[1])-1
    k=CO.index(c)
    for x in sorted(map(q,S))+sorted(map(q,G))+[q(K)]:k=k<<7|x
    return k
C=[('ii','68','49 87','47 79'),('ii','68','58 87','47 79'),('ii','59','58 78','48 87'),('ii','68','58 78','46 86'),('fi','28','49 58','27 67'),('fi','28','47 49','27 67'),('fi','38','49 58','39 56'),('fi','28','49 58','38 67'),('fi','28','47 49','38 67'),
('if','88','58 78','56 77'),('if','78','49 69','46 77'),('if','78','58 68','46 87'),('if','78','58 68','47 87'),('if','78','58 69','48 79'),('if','88','67 69','46 78'),('ii','68','48 78','47 77')]
KS={key(c,k,g.split(),s.split()):(c,k,g,s)for c,k,g,s in C}
def f(a):
    na,nb,ra,rb,res,F=g1(a);o=[]
    for u in(0,1):
        for k,i in zip(*F[u]):
            if k in KS:o.append((k,u,i,(res-1/(1+10**((rb-ra)/400)))*(1-2*u)))
    return o and(o,[jo.usi(m)for m in a[5]],(na,nb))
R=collections.defaultdict(list)
for y in(2021,2022,2023,2024,2025,2026):
    A=pickle.load(open(f'a{y}.pkl','rb'))
    with Pool(2)as P:
        for x in P.imap(f,A,300):
            if x:
                for k,u,i,z in x[0]:R[k].append((u,i,round(z,3),' '.join(x[1]),x[2][u],y))
    print(y,flush=True)
random.seed(3);json.dump([dict(d=KS[k],n=len(v),g=random.sample(v,min(80,len(v))))for k,v in R.items()],open('samp.json','w'))
for k,v in R.items():print(KS[k],len(v),round(sum(x[2]for x in v)/len(v),3))
