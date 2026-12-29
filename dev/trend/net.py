import json,collections,sys,numpy as np;sys.path.insert(0,'/home/claude/li');from sen import *
try:cal=sorted(json.load(open('/home/claude/li/cal.json')))
except:cal=[]
def R24(r):
    if len(cal)<2:return r
    x=[a for a,_ in cal];y=np.maximum.accumulate([b for _,b in cal])
    if r<x[0]:return max(300,y[0]-(x[0]-r))
    if r>x[-1]:return y[-1]+(r-x[-1])*.8
    return float(np.interp(r,x,y))
JP=len(sys.argv)>1 and sys.argv[1]=='jp'
G=[]
for l in open('/home/claude/li/g.jsonl'):
    try:G.append(json.loads(l))
    except:pass
bt=sum(any(g['b'])for g in G);C=collections.defaultdict(collections.Counter);pl=collections.defaultdict(set);cc=collections.Counter();us=collections.Counter();N=0;big=0
W=collections.defaultdict(list)
for g in sorted(G,key=lambda g:-g['t']):
    if any(g['b']):continue
    z=senkei([usi(s)for s in g['m'].split()[:44]])
    if not z:big+=1;continue
    N+=1
    for u in(0,1):
        us[g['j'][u]]+=1
        if JP and g['j'][u]!='JP':continue
        b=min(2600,max(600,600+int((R24(g['r'][u])-600)//400*400)))
        if cc[g['u'][u],b]>=20:continue
        cc[g['u'][u],b]+=1;pl[b].add(g['u'][u]);C[b][z[0][u]]+=1;C[b]['n']+=1;C[b]['furi']+=z[1][u]
print('全',len(G),'BOT含む',bt,'使用',N,'不正',big,'国',us.most_common(6))
B=[]
for b in sorted(C):
    n=C[b]['n'];print(b,n,'人',len(pl[b]),'furi %.0f ta %.0f'%(100*C[b]['furi']/n,100*C[b]['ta']/n),{str(k):round(100*C[b][k]/n,1)for k in sorted(IDS+[None],key=lambda k:-C[b][k])})
    B.append(dict(lo=b,n=n,p=len(pl[b]),ta=round(100*C[b]['ta']/n),r={k:round(100*C[b][k]/n,1)for k in IDS},furi=round(100*C[b]['furi']/n)))
import datetime as d
z=[d.datetime.fromtimestamp(f(g['t']for g in G)/1000)for f in(min,max)]
json.dump(dict(n=N,yr=f'{z[0].year}年{z[0].month}月〜{z[1].year}年{z[1].month}月',bands=B),open('/home/claude/li/net.json','w'))
