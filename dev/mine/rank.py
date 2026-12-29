import json,re
src=open('/home/claude/shogi/web/senpo.js').read();C=[(n,q.split())for n,q in re.findall(r"\['([^']+)','([KGSRPLNB0-9 ]+)'",src)]
sq=lambda s:f"{s//9+1}{s%9+1}"
def pcs(o):a=[sq(x)for x in o['q']];return{'K':[a[4]],'G':a[2:4],'S':a[:2]}
def name(o):
    p=pcs(o);r=[]
    for n,q in C:
        k=[x for x in q if x[0]in'KGS']
        if k and k[0][0]=='K' and all(x[1:]in p[x[0]]for x in k):r.append((len(k),n))
    return [n for _,n in sorted(r,reverse=True)][:3]
def t(o):a=pcs(o);return f"玉{a['K'][0]} 金{'・'.join(a['G'])} 銀{'・'.join(a['S'])}"
if __name__=='__main__':
    A={(o['c'],tuple(o['q'])):o for o in json.load(open('fa.json'))};B={(o['c'],tuple(o['q'])):o for o in json.load(open('fb.json'))};L=[]
    for k,a in A.items():
        b=B.get(k)
        if not b or min(a['n'],b['n'])<60:continue
        L.append((min(a['m']-a['se'],b['m']-b['se']),min(a['pm']-a['pse'],b['pm']-b['pse']),a,b))
    print('比べた形',len(L));L=[x for x in L if x[1]>0 and x[0]>0];L.sort(key=lambda x:-min(x[0],x[1]));print('前半・後半とも平均より上',len(L))
    for c in('ii','if','fi','ff'):
        print('==',{'ii':'相居飛車','if':'対振り飛車','fi':'振り飛車','ff':'相振り'}[c]);n=0
        for x in L:
            a,b=x[2:]
            if a['c']!=c:continue
            n+=1
            if n>32:break
            print(t(a),'|',f"{a['n']}+{b['n']}局 {a['pm']*100:+.1f} {b['pm']*100:+.1f} (誤差{b['pse']*100:.1f}) 対局者{b['pos']}/{b['pt']} {b['i']:.0f}手",'|','、'.join(name(a)))
