import pickle,collections,json,sys
sys.path.insert(0,'/home/claude/li')
from sen import ST
PC='?PLNSBRGK'
def sfen(b,h,s):
    o=[]
    for r in range(9):
        t='';e=0
        for f in range(8,-1,-1):
            v=b[f*9+r]
            if not v:e+=1;continue
            if e:t+=str(e);e=0
            k=v&15;pr=k>8
            if pr:k={9:1,10:2,11:3,12:4,13:5,14:6}[k]
            c=PC[k];t+=('+' if pr else '')+(c.lower() if v>>4 else c)
        o.append(t+(str(e) if e else ''))
    H=''
    for u in(0,1):
        for k in(6,5,7,4,3,2,1):
            n=h[u][k]
            if n:H+=(str(n) if n>1 else '')+(PC[k].lower() if u else PC[k])
    return '/'.join(o)+(' w ' if s else ' b ')+(H or '-')
def play(b,h,s,m):
    to=m&127;fr=m>>7&127;pr=m>>14&1
    if fr>80:h[s][fr-80]-=1;b[to]=(fr-80)|s<<4
    else:
        v=b[fr];c=b[to];b[fr]=0
        if c:
            k=c&15;k=k-8 if k>8 else k
            h[s][k]+=1
        b[to]=v+8 if pr else v
def fnv(s):
    a=0x811c9dc5;z=0x1000193
    for c in s.encode():a=((a^c)*z)&0xffffffff
    e=5381
    for c in s.encode():e=((e*33)^c)&0xffffffff
    return a,e
if __name__=='__main__':
    N=30;D=collections.defaultdict(lambda:[collections.defaultdict(lambda:[0,0]) for _ in range(3)])
    G=pickle.load(open('games.pkl','rb'));cap=collections.Counter()
    for r,mv,w,us,t in G:
        b=ST[:];h=[[0]*9,[0]*9]
        for i,m in enumerate(mv[:N]):
            u=i&1;k=sfen(b,h,u);z=0 if r[u]<1200 else 1
            if cap[us[u],k]<8: # 1人の偏りを抑える
                cap[us[u],k]+=1;a=D[k][z][m];a[0]+=1;a[1]+=1 if w==('sente','gote')[u] else .5 if w is None else 0
            play(b,h,u,m)
    R=pickle.load(open('/home/claude/fg/r.pkl','rb'));na=0
    for x in R:
        if min(x[1],x[2])<3500 or abs(x[1]-x[2])>=200:continue
        na+=1;b=ST[:];h=[[0]*9,[0]*9]
        for i,(f,to,pc,pr) in enumerate(x[8][:N]):
            u=i&1;k=sfen(b,h,u);m=to|((80+pc)<<7 if f is None else f<<7|(1<<14 if pr else 0))
            if k in D or i<N:a=D[k][2][m];a[0]+=1;a[1]+=x[5] if u==0 else 1-x[5]
            play(b,h,u,m)
    B={}
    for k,v in D.items():
        n=[sum(a[0] for a in z.values()) for z in v]
        if n[0]+n[1]>=12 or(n[2]>=40 and n[0]+n[1]>=3):B[k]=[{m:tuple(a) for m,a in z.items()} for z in v]
    pickle.dump(B,open('book.pkl','wb'));print('局面',len(B),'AI局',na,'人12以上',sum(1 for v in B.values() if sum(a[0] for z in v[:2] for a in z.values())>=12))
    hs=collections.Counter(fnv(k) for k in B);print('衝突',sum(c>1 for c in hs.values()));k=max(B,key=lambda k:len(k));print(k)
    st=[k for k in B if k.startswith('lnsgkgsnl/1r5b1/ppppppppp/9/9/9')];print(st[0],sorted(((a[0],m) for m,a in B[st[0]][1].items()),reverse=True)[:4])
