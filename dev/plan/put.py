import json,glob
W='/home/claude/shogi/web/';O='/tmp/b23/';K=json.load(open(O+'kaisetsu.json'));JK=json.load(open(O+'jkai.json'));J=json.load(open(O+'jissen.json'));n=[0,0,0,0]
al={}
for f in glob.glob('kai?.jsonl'):
    for l in open(f):
        k,s,Y,a=json.loads(l)
        if Y:(K if k=='k' else JK)[s]=Y;n[0 if k=='k' else 1]+=1
        if k=='j':al[s]=a
for q in J['jis']+J['bk']:
    if q.get('al') and q['s'] in al:
        if al[q['s']]:q['al']=al[q['s']];n[2]+=1
        else:q.pop('al');n[3]+=1
for f,o in(('kaisetsu.json',K),('jkai.json',JK),('jissen.json',J)):json.dump(o,open(W+f,'w'),ensure_ascii=False,separators=(',',':'))
print('更新',n,len(K),len(JK))
def good(D):return ' '.join(v['res'] for Y in D.values() for v in Y['V'])+' '.join(Y['aim'] for Y in D.values())
for nm,D in(('次の一手',K),('実戦',JK)):
    g=good(D);print(nm,{w:g.count(w) for w in('歩の損','の損','で損','損ですが','渡した駒は取り返せます','勝率','の得','詰み')},'空',sum(1 for Y in D.values() if not Y['eye'] and not Y['aim'] and not Y['V']))
b=' '.join(w for D in(K,JK) for Y in D.values() for w in Y['W']);print('ほかの手',{w:b.count(w) for w in('歩の損','の損','で損')})
