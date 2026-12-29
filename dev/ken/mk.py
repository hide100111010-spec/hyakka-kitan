# wide.json と out*.jsonl から、アプリ用の kdb.json（実戦の広い分岐）と ken.json（戦法の先の研究）を作る
import json,glob,os
W='/home/claude/shogi/web/';D=json.load(open(W+'jdb.json'))['P']
hk=lambda h:(lambda a,b:a+b[:3])(*h.split('.'))
O={}
for h,s in json.load(open('wide.json')).items():
    if h in D:
        k={m[0]for m in D[h]['m']};a,b=s.split(';',1);L=[x for x in b.split(';')if x.split(',')[0]not in k]
        if not L:continue
        s=a+';'+';'.join(L)
    O[hk(h)]=s
K={}
for f in sorted(glob.glob('out?.jsonl')):
    for l in open(f):
        for h,L in json.loads(l)['R'].items():
            k=hk(h);o=K.get(k)
            if o:
                g={m[0]for m in o};L=o+[m for m in L if m[0]not in g];L.sort(key=lambda m:-m[1])
            K[k]=L
K={k:';'.join(','.join(map(str,m))for m in L)for k,L in K.items()}
for n,o in(('kdb',O),('ken',K)):
    json.dump(o,open(W+n+'.json','w'),separators=(',',':'));print(n,len(o),os.path.getsize(W+n+'.json'))
import re
print('全体の局面',len(set(O)|set(K)|{hk(h)for h in D}))
