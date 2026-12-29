import json,glob,math,collections,sys
D=collections.defaultdict(lambda:[0,0.,0,0])
for f in glob.glob('r*.jsonl'):
    for l in open(f):
        L,v,r,n,nd,i=json.loads(l);d=D[L,v];d[0]+=1;d[1]+=(r+1)/2;d[2]+=nd;d[3]+=n
for k,(n,w,nd,pl)in sorted(D.items()):
    p=(w+.5)/(n+1);e=lambda q:400*math.log10(max(.01,min(.99,q))/(1-max(.01,min(.99,q))));s=math.sqrt(p*(1-p)/n);print(k,n,'局',round(100*p),'%  点差',round(e(p)),'(',round(e(p-s)),'〜',round(e(p+s)),') 読み',nd//n,'手数',pl//n)
