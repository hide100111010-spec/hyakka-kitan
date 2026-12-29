# 定跡データベースの木を作る。強いAI（年ごと）と人（2026年）の棋譜から、局面ごとに指された手の数と勝率を数える
import pickle,json,collections,sys
sys.path[:0]=['/home/claude/net/trend'];import jo
from sen import ST,usi as u2
Y=(2016,2018,2020,2022,2024,2026);PLY=44
N=collections.defaultdict(lambda:[[0]*6,{},0]);PS={}
def add(mv,res,yi):
    b=ST[:];h=[[0]*9,[0]*9]
    for i,m in enumerate(mv[:PLY]):
        k=jo.key(b,h,i&1);a=N[k];w=res if i%2==0 else 1-res
        if yi<6:a[0][yi]+=1
        else:a[2]+=1
        x=a[1].setdefault(m,[[0]*6,[0.]*6,0,0.])
        if yi<6:x[0][yi]+=1;x[1][yi]+=w
        else:x[2]+=1;x[3]+=w
        jo.step(b,h,i&1,m)
for i,y in enumerate(Y):
    for r in pickle.load(open(f'/home/claude/evo/r{y}.pkl','rb')):add(r[3],r[1],i)
import subprocess
if not __import__('os').path.exists('hu.jsonl'):
    open('cv.js','w').write("const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const o=[];for(const l of fs.readFileSync('/home/claude/zk/hum.jsonl','utf8').trim().split('\\n')){const[r,m,s]=JSON.parse(l);if(s!='sente'&&s!='gote')continue;o.push(JSON.stringify([m.slice(0,44).map(usi),s=='sente'?1:0]));}fs.writeFileSync('hu.jsonl',o.join('\\n'));")
    subprocess.run(['node','cv.js'],check=True)
for l in open('hu.jsonl'):
    m,s=json.loads(l);add([u2(u)for u in m],s,6)
# 根から、よく出た局面だけをたどる
from collections import deque
b0=ST[:];h0=[[0]*9,[0]*9];Q=deque([(b0,h0,0,[])]);P={};done=set()
while Q:
    b,h,i,pre=Q.popleft();k=jo.key(b,h,i&1)
    if k in done or i>=PLY:continue
    done.add(k);a=N.get(k)
    if not a:continue
    n=sum(a[0]);hn=a[2]
    if n<50 and hn<60:continue
    M=[]
    for m,x in a[1].items():
        t=sum(x[0]);sh=max([x[0][j]/a[0][j]for j in range(6)if a[0][j]>=25]or[0]);hs=x[2]/hn if hn>=30 else 0
        if t>=12 and sh>=.07 or t>=60 or x[2]>=12 and hs>=.07:M.append((m,x))
    if not M:continue
    M.sort(key=lambda z:-(z[1][0][5]*3+z[1][0][4]*1.5+sum(z[1][0][:4])*.3+z[1][2]*.5))
    P[jo.jhash(jo.sfen(b,h,i&1))]=dict(i=i,pre=pre,n=a[0],h=hn,m=[[jo.usi(m),x[0],[round(100*w/c)if c>=10 else None for w,c in zip(x[1],x[0])],x[2],round(100*x[3]/x[2])if x[2]>=8 else None]for m,x in M[:9]])
    for m,x in M[:9]:
        b2=b[:];h2=[h[0][:],h[1][:]];jo.step(b2,h2,i&1,m);Q.append((b2,h2,i+1,pre+[jo.usi(m)]))
json.dump(P,open('tree.json','w'));L=collections.Counter(p['i']for p in P.values());print('局面',len(P),'手',sum(len(p['m'])for p in P.values()),sorted(L.items()))
import os;print(os.path.getsize('tree.json'))
