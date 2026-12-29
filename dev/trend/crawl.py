# Lishogi公式API。1接続ずつ、429は60秒以上待つ。利用者名は保存しない
import urllib.request,urllib.error,json,time,random,collections,zlib,sys,os
os.chdir('/home/claude/li');SALT=os.urandom(8);SINCE=int((time.time()-365*86400)*1000);T0=time.time();LIM=float(sys.argv[1])
H={'Accept':'application/x-ndjson','User-Agent':'hyakka-kitan stats (one request at a time; github.com/hide100111010-spec/hyakka-kitan)'}
def get(u,h=H):
    for k in range(4):
        try:return urllib.request.urlopen(urllib.request.Request('https://lishogi.org'+u,headers=h),timeout=90).read().decode()
        except urllib.error.HTTPError as e:
            if e.code==429:print('429',flush=True);time.sleep(70);continue
            return ''
        except Exception as e:time.sleep(5)
    return ''
Q=collections.defaultdict(list);seen=set();gid=set();cnt=collections.Counter();q429=0
def add(n,r):
    if n not in seen:seen.add(n);Q[min(5,max(0,int((r-900)//250)))].append(n)
for u in json.loads(get('/player/top/200/realTime',{**H,'Accept':'application/vnd.lishogi.v3+json'}))['users']:add(u['id'],u['perfs']['realTime']['rating'])
out=open('g.jsonl','w');nu=0
while time.time()-T0<LIM and any(Q.values()):
    b=min((k for k in Q if Q[k]),key=lambda k:cnt[k]);n=Q[b].pop(random.randrange(len(Q[b])));nu+=1
    for l in get(f'/api/games/user/{n}?since={SINCE}&max=120&rated=true&perfType=realTime').split('\n'):
        if not l.strip():continue
        g=json.loads(l);P=g['players']
        a=[P[c].get('user') for c in('sente','gote')]
        if not all(a):continue
        r=[P[c].get('rating',0) for c in('sente','gote')]
        for x,y in zip(a,r):
            if x.get('title')!='BOT':add(x['id'],y)
        if g['id'] in gid or g['variant']!='standard' or g.get('initialSfen') or len(g.get('moves','').split())<30:continue
        gid.add(g['id']);bt=[x.get('title')=='BOT' for x in a]
        c=g.get('clock') or {}
        for y in r:cnt[min(5,max(0,int((y-900)//250)))]+=1
        out.write(json.dumps(dict(t=g['createdAt'],r=r,b=bt,u=[zlib.crc32(SALT+x['id'].encode()) for x in a],p=[P[k].get('provisional',False) for k in('sente','gote')],w=g.get('winner'),s=g['status'],m=g['moves'],c=[c.get('initial'),c.get('byoyomi')],j=[x.get('countryCode') for x in a]))+'\n')
    if nu%20==0:out.flush();print(int(time.time()-T0),'人',nu,'局',len(gid),'待ち',sum(map(len,Q.values())),dict(cnt),flush=True)
    time.sleep(1)
print('end',nu,len(gid))
