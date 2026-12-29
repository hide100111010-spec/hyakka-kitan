# 実戦の棋譜から、よく出た局面をできるだけ広く拾う（説明なし・手と回数と勝率だけ）
import pickle,json,collections,sys,os
sys.path[:0]=['/home/claude/net/trend'];import jo
from sen import ST,usi as u2
PLY=46;Y=(2016,2018,2020,2022,2024,2026);G=[]
for y in Y:
    for r in pickle.load(open(f'/home/claude/evo/r{y}.pkl','rb')):G.append((r[3],r[1],0))
na=len(G)
for l in open('/home/claude/db/hu.jsonl'):
    m,s=json.loads(l);G.append(([u2(u)for u in m],s,1))
seen=set()
for l in open('/home/claude/zk/hum2.jsonl'):
    pass
print('局',na,len(G)-na,flush=True)
import random;random.seed(1);random.shuffle(G)
# 1回目: 局面の回数を数える（親が3回以上出た局面だけ先へ進む）。2回目: 手を数える
def walk(mv,f):
    b=ST[:];h=[[0]*9,[0]*9]
    for i,m in enumerate(mv[:PLY]):
        if not f(hash(jo.key(b,h,i&1)),i,m,b,h):return
        jo.step(b,h,i&1,m)
C=collections.Counter()
for mv,w,k in G:
    def f(x,i,m,b,h):
        C[x]+=1;return True
    walk(mv,f)
keep={x for x,n in C.items()if n>=7};print('局面',len(C),'→',len(keep),flush=True);del C
N={}
for mv,w,k in G:
    def f(x,i,m,b,h):
        if x not in keep:return True
        a=N.get(x)
        if a is None:a=N[x]=[jo.jhash(jo.sfen(b,h,i&1)),{},[0,0],i]
        a[2][k]+=1;v=w if i%2==0 else 1-w;z=a[1].setdefault(jo.usi(m),[0,0.,0,0.]);z[k*2]+=1;z[k*2+1]+=v;return True
    walk(mv,f)
O={}
for h,M,(n,hn),i in N.values():
    L=[]
    for u,(a,aw,q,qw)in M.items():
        if a>=max(3,n*.04)or q>=max(3,hn*.05)or a+q>=25:L.append((a/(n or 1)*(1 if n>=20 else .5)+q/(hn or 1)*(.6 if n>=20 else 1),u,a,round(100*aw/a)if a>=8 else'',q,round(100*qw/q)if q>=8 else''))
    if not L:continue
    L.sort(reverse=True);O[h]=f'{n},{hn};'+';'.join(','.join(map(str,x[1:])).rstrip(',')for x in L[:8])
json.dump(O,open('wide.json','w'),separators=(',',':'))
print('保存',len(O),os.path.getsize('wide.json'),sorted(collections.Counter(a[3]//5*5 for a in N.values()).items()),flush=True)
