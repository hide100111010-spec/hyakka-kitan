# 実戦に出た「玉・金銀・飛車」の配置を全部数え、相手側の駒組みの見本も集める
import pickle,json,collections,sys,glob
sys.path[:0]=['/home/claude/net/trend'];import jo
from sen import ST,usi as u2
def run():
    K=collections.Counter();OP=collections.defaultdict(collections.Counter)
    H=[json.loads(l)for l in open('hum.jsonl')]
    # アプリの指し手の番号 → (from,to,drop,promo) はcoreと同じ並びなので、usi 済みの物だけ使う
    for y in(2016,2018,2020,2022,2024,2026):
        for g in pickle.load(open(f'/home/claude/evo/r{y}.pkl','rb')):
            b=ST[:];h=[[0]*9,[0]*9];cap=False;seen=set()
            for i,m in enumerate(g[3]):
                f,t,pc,pr=m
                if f is not None and b[t]:cap=True
                if f is None:cap=True
                u=i&1;jo.step(b,h,u,m)
                q=tuple(sorted((v&15,(80-s if u else s))for s,v in enumerate(b)if v and v>>4==u and(v&15)in(4,6,7,8)))
                if q not in seen:seen.add(q);K[q]+=1
                if i==23 and not cap and y>=2020:
                    rk=[s for s,v in enumerate(b)if v==6|16];fr=rk[0]//9+1 if rk else 0
                    k='ibi'if fr==8 else'furi'if fr in(2,3,4,5)else None
                    if k:OP[k][tuple(sorted((v,s)for s,v in enumerate(b)if v>>4==1))]+=1
    return K,OP
K,OP=run();print(len(K),{k:len(v)for k,v in OP.items()})
json.dump({' '.join(f'{a}.{b}'for a,b in q):n for q,n in K.items()},open('seen.json','w'))
out={}
for k,v in OP.items():
    L=[];kk=set()
    for q,n in v.most_common(4000):
        z=tuple(x for x in q if x[0]&15 in(4,6,7,8))
        if z in kk:continue
        kk.add(z);L.append([n,list(q)])
        if len(L)>=14:break
    out[k]=L;print(k,[a[0]for a in L])
json.dump(out,open('opp.json','w'))
