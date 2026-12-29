# book.pkl・bout.txt・f*.json・b0.json から ima.json / jissen.json / jkai.json を作る。 引数 bkq なら、序盤の分かれ道の候補だけを書き出す
import pickle,json,math,sys,glob,collections
sys.path.insert(0,'/home/claude/li')
from book import fnv,sfen,play
from sen import ST,senkei
W='/home/claude/shogi/web/';wp=lambda v:1/(1+math.exp(-v/540))
B=pickle.load(open('book.pkl','rb'));K=pickle.load(open('keys.pkl','rb'));EV={}
for k,l in zip(K,open('bout.txt')):
    a=l.strip().split('|')
    if len(a)<2 or len(a[0].split())<2:continue
    bm,bs=map(int,a[0].split());o={bm:bs}
    for x in a[1:]:
        m,v=x.split()
        if v!='x':o[int(m)]=int(v)
    top=max(o.values());EV[k]=(max(o,key=o.get),top,o)
print('評価済み',len(EV),'/',len(K))
def us(m):
    t=m&127;f=m>>7&127;q=lambda s:str(s//9+1)+'abcdefghi'[s%9]
    return '?PLNSBRG'[f-80]+'*'+q(t) if f>80 else q(f)+q(t)+('+' if m>>14&1 else '')
def fm(m):
    t=80-(m&127);f=m>>7&127;f=f if f>80 else 80-f;return t|f<<7|(m>>14&1)<<14
def fsf(k): # 手番が先手になるように盤を回す
    b,s,h=k.split(' ')
    if s=='b':return k
    import re
    r=[re.findall(r'\+?[A-Za-z]|\d',x)[::-1]for x in b.split('/')][::-1];sw=lambda c:c.swapcase()
    H=re.findall(r'(\d*)([A-Za-z])',h);U=[n+sw(c)for n,c in H];hh=''.join([x for x in U if x[-1].isupper()]+[x for x in U if x[-1].islower()])or'-'
    return'/'.join(''.join(sw(x)for x in l)for l in r)+' b '+hh
def ply(k):
    return PLY.get(k,0)
G=pickle.load(open('games.pkl','rb'))
if len(sys.argv)>1 and sys.argv[1]=='bkq':
    PLY={}
    for r,mv,w,us_,t in G:
        b=ST[:];h=[[0]*9,[0]*9]
        for i,m in enumerate(mv[:30]):
            k=sfen(b,h,i&1)
            if k in EV and k not in PLY:PLY[k]=i
            play(b,h,i&1,m)
    o=[];meta=[];same=collections.Counter();P2=[]
    def row(k,x,y,pv,n,q,qa,m):
        w=k.split(' ')[1]=='w';f=(lambda a:us(fm(a)if w else a)if a is not None else'-');key=(f(x),f(y),m['z'])
        if same[key]>=2:return
        same[key]+=1;o.append('|'.join([fsf(k),f(x),f(y),f(pv),'-',str(n),'0','%.3f'%q,'0','%.3f'%qa,'1','0','0']));meta.append(m)
    def board(k):
        b,s,h=k.split(' ');B_=[0]*81;import re
        for r,l in enumerate(b.split('/')):
            f=8
            for c in re.findall(r'\+?[A-Za-z]|\d',l):
                if c.isdigit():f-=int(c);continue
                p='?PLNSBRGK'.index(c[-1].upper());p={1:9,2:10,3:11,4:12,5:13,6:14}[p] if c[0]=='+' else p
                B_[f*9+r]=p|(16 if c[-1].islower()else 0);f-=1
        H=[[0]*9,[0]*9]
        for n,c in re.findall(r'(\d*)([A-Za-z])',h):H[c.islower()]['?PLNSBRG'.index(c.upper())]=int(n or 1)
        return B_,H,int(s=='w')
    for k,(bm,bs,ev) in sorted(EV.items(),key=lambda x:-sum(a[0]for z in B[x[0]][:2]for a in z.values())):
        H=collections.Counter()
        for z in B[k][:2]:
            for m,a in z.items():H[m]+=a[0]
        n=sum(H.values())
        if n<12 or ply(k)<3 or wp(bs)<.3 or wp(bs)>.94:continue
        L=sorted(((c,m)for m,c in H.items()if m in ev and c>=3 and c/n>=.05 and wp(bs)-wp(ev[m])>=.06),reverse=True)
        if not L:continue
        c,m=L[0]
        if len([x for x in ev if wp(bs)-wp(ev[x])<.025])<=2:row(k,bm,m,None,ply(k),wp(bs),wp(ev[m]),dict(c=n,f=round(100*c/n),g=round(100*H[bm]/n),z='a'))
        for c,m in L[:2]:
            b,h,u=board(k);play(b,h,u,m);P2.append((sfen(b,h,1-u),k,m,c,n,ply(k)+1,1-wp(ev[m]),1-wp(bs)))
    import subprocess
    R=subprocess.run(['./bk'],input='\n'.join(p[0]+' 1|'for p in P2)+'\n',capture_output=True,text=True).stdout.strip().split('\n')
    for p,l in zip(P2,R):
        bm,bs=map(int,l.split('|')[0].split());q=wp(bs)
        if q<.5 or q>.95:continue
        row(p[0],bm,None,p[2],p[5],q,p[7],dict(c=p[3],n0=p[4],z='p'))
    open('bkq.txt','w').write('\n'.join(o)+'\n');json.dump(meta,open('bkm.json','w'));print('分かれ道の候補',len(o),collections.Counter(m['z']for m in meta));sys.exit()
# ima.json
cut=1200;kk={}
for k,(bm,bs,ev) in EV.items():
    L=[]
    for z in B[k]:
        a=[]
        for m,(n,w) in sorted(z.items(),key=lambda x:-x[1][0])[:6]:a+=[m,n,round(w)]
        L.append(a)
    ks=[m for z in L for m in z[0::3]]
    kk['.'.join(b36 for b36 in map(lambda v:__import__('numpy').base_repr(v,36).lower(),fnv(k)))]=L+[bm,[[m,max(0,round(1000*(wp(bs)-wp(ev[m]))))]for m in dict.fromkeys(ks)if m in ev]]
yr=json.load(open(W+'trend.json'))['net']['yr'];v=int(__import__('time').time())//86400
json.dump(dict(v=v,cut=cut,yr=yr,k=kk),open(W+'ima.json','w'),separators=(',',':'))
# 問題
F=[];
for f in sorted(glob.glob('f?.json')):F+=json.load(open(f))
bk=json.load(open('b0.json'));M=json.load(open('bkm.json'))
want={x['p']['s']:x for x in F};TI={'ai':'ai'}
# 対局の戦型（手番の人から見た相手の戦型）を付ける
def usi_t(m):
    f=m>>7&127;return(None,m&127,f-80,0)if f>80 else(f,m&127,0,m>>14&1)
need=set(want);hit={}
byply=collections.defaultdict(set)
for x in F:byply[x['p']['n']].add(x['p']['s'])
for r,mv,w,us_,t in G:
    if min(r)<250:continue
    b=ST[:];h=[[0]*9,[0]*9];top=min(len(mv),104);c=None
    for i,m in enumerate(mv[:top]):
        if i in byply:
            # 直前の手だけで絞ってから比べる
            k=fsf(sfen(b,h,i&1))
            if k in byply[i] and k not in hit:
                z=senkei([usi_t(q)for q in mv[:44]]);
                if z:hit[k]=z[0][1-(i&1)]
        play(b,h,i&1,m)
jis=[];Y={}
for x in F:
    p=x['p'];p.pop('i',None);p.pop('R',None);o=hit.get(p['s'])
    if o and o!='ta':p['o']=[o]
    jis.append(p);Y[p['s']]=x['Y']
BK=[]
for x in bk:
    p=x['p'];m=dict(M[p.pop('i')]);p.pop('R',None);p.pop('h',None);p.update(m);p['r']=max(300,p['r']);p['t']='op';BK.append(p);Y[p['s']]=x['Y']
DUMP=lambda:(json.dump(dict(v=v,yr=yr,jis=jis,bk=BK),open(W+'jissen.json','w'),ensure_ascii=False,separators=(',',':')),json.dump(Y,open(W+'jkai.json','w'),ensure_ascii=False,separators=(',',':')))
for p in jis+BK:
    y=Y[p['s']];a=p.get('al','').split('では、')[0].split('と')[0].split('の王手')[0]
    if a and y.get('W') and y['W'][0].startswith(a):y['W']=[]
DUMP()
import os
print('実戦',len(jis),'分かれ道',len(BK),'戦型つき',sum('o'in p for p in jis),{f:os.path.getsize(W+f)//1000 for f in('ima.json','jissen.json','jkai.json')},collections.Counter(p['t']for p in jis),sorted(p['r']for p in jis)[::max(1,len(jis)//9)])
