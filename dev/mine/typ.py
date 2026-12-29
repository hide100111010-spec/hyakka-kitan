import json,collections,sys
sys.path[:0]=['/home/claude/net/trend','/home/claude/li'];import jo
from sen import ST,usi as u2
S=json.load(open('samp.json'));sq=lambda s:f"{s//9+1}{s%9+1}"
for w in(['ii','68','49 87','47 79'],['ii','68','58 87','47 79'],['fi','28','47 49','27 67'],['fi','28','49 58','27 67'],['if','88','58 78','56 77']):
    x=next(s for s in S if s['d']==w);A=collections.Counter();O=collections.Counter();Y=collections.Counter();N=collections.Counter();ply=[]
    for u,i,z,mv,nm,y in x['g']:
        b=ST[:];h=[[0]*9,[0]*9]
        for j,m in enumerate(mv.split()[:i+1]):jo.step(b,h,j&1,u2(m))
        Y[y]+=1;N[nm]+=1;ply.append(i+1)
        for s,v in enumerate(b):
            if v:
                me=v>>4==u;q=80-s if u else s;t='?歩香桂銀角飛金玉と杏圭全馬龍'[v&15]
                (A if me else O)[t+sq(q)]+=1
        for t in(1,5,6):
            for a in(0,1):
                if h[a^u][t]:(A if a==0 else O)['持'+'?歩香桂銀角飛'[t]]+=1
    n=len(x['g']);print(w,'全',x['n'],'手数',sorted(ply)[n//2],dict(Y),'対局者',len(N),N.most_common(3));print(' 自',' '.join(f'{k}:{v*100//n}'for k,v in A.most_common(34)if v*100//n>=30));print(' 相',' '.join(f'{k}:{v*100//n}'for k,v in O.most_common(40)if v*100//n>=35 and k[0]!='歩'))
