# 年ごとの割合・勝率・本線と、定跡の分岐の人気の移り変わり。使い方: python3 evo.py <アプリのフォルダ>
import pickle,sys,collections,json,glob,re
sys.path[:0]=['/home/claude/net/trend','/home/claude/li'];import jo
from sen import usi as u2,ST
APP=sys.argv[1]
Y=sorted(int(re.search(r'r(\d+)',f)[1])for f in glob.glob('/home/claude/evo/r20*.pkl'))
U=jo.usi
out=dict(y=Y,n=[],cat={},line={},br={})
D={}
for y in Y:
    R=pickle.load(open(f'/home/claude/evo/r{y}.pkl','rb'));out['n'].append(len(R))
    d=D[y]=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0.]));C=collections.defaultdict(list)
    for r in R:
        b=ST[:];h=[[0]*9,[0]*9];C[jo.cat(r[2])].append(r)
        for i,m in enumerate(r[3]):
            a=d[jo.key(b,h,i&1)][m];a[0]+=1;a[1]+=r[1]if i%2==0 else 1-r[1];jo.step(b,h,i&1,m)
    for k,G in C.items():
        out['cat'].setdefault(k,{})[y]=[round(100*len(G)/len(R),1),round(100*sum(g[1]for g in G)/len(G))]
        if len(G)<80 or k in('その他','相振り飛車'):continue
        E=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0.]))
        for g in G:
            b=ST[:];h=[[0]*9,[0]*9]
            for i,m in enumerate(g[3]):a=E[jo.key(b,h,i&1)][m];a[0]+=1;a[1]+=g[1]if i%2==0 else 1-g[1];jo.step(b,h,i&1,m)
        b=ST[:];h=[[0]*9,[0]*9];mv=[]
        while len(mv)<46:
            a=E.get(jo.key(b,h,len(mv)&1))
            if not a or sum(x[0]for x in a.values())<10:break
            m=max(a,key=lambda x:a[x][0]);mv.append(U(m));jo.step(b,h,(len(mv)-1)&1,m)
        out['line'].setdefault(k,{})[y]=mv
J=json.load(open(APP+'/joseki.json'))+(json.load(open(APP+'/trend.json')).get('add')or[])
for c in J:
    L=[(0,c['mv'])]+[(i+1,c['mv'][:b['at']]+b['mv'])for i,b in enumerate(c.get('br')or[])]
    for li,mv in L:
        b=ST[:];h=[[0]*9,[0]*9];st=0 if not li else c['br'][li-1]['at']
        for k,s in enumerate(mv):
            m=u2(s);u=k&1
            if k>=max(4,st):
                q=jo.key(b,h,u);S=[]
                for y in Y:
                    a=D[y].get(q);n=sum(x[0]for x in a.values())if a else 0;S.append((n,{U(z):x for z,x in a.items()}if a else{}))
                ok=[i for i,x in enumerate(S)if x[0]>=30]
                if len(ok)>=2:
                    P={}
                    for z in set().union(*[S[i][1]for i in ok]):
                        v=[round(100*S[i][1][z][0]/S[i][0])if i in ok and z in S[i][1]else(0 if i in ok else None)for i in range(len(Y))]
                        w=[round(100*S[i][1][z][1]/S[i][1][z][0])if z in S[i][1]and S[i][1][z][0]>=20 else None for i in range(len(Y))]
                        P[z]=[v,w]
                    sw=max((max(x for x in v[0]if x is not None)-min(x for x in v[0]if x is not None))for v in P.values())
                    top={z for z in P if max(x or 0 for x in P[z][0])>=15}|{s}
                    if sw>=22:out['br'].setdefault(c['id'],[]).append(dict(h=jo.jhash(jo.sfen(b,h,u)),pre=mv[:k],li=li,k=k,b=s,n=[x[0]for x in S],m={z:P.get(z,[[0]*len(Y),[None]*len(Y)])for z in top}))
            jo.step(b,h,u,m)
json.dump(out,open('/home/claude/evo/evo.json','w'),ensure_ascii=False)
print(Y,out['n'])
for k,v in out['cat'].items():print(k,v)
for k,v in out['line'].items():
    for y,m in v.items():print(k,y,len(m),' '.join(m))
for k,v in out['br'].items():
    for x in v:print(k,x['li'],x['k'],'本',x['b'],x['n'],{z:q for z,q in x['m'].items()})
