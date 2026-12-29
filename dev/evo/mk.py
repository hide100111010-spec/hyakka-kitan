import json,sys;sys.path.insert(0,'/home/claude/evo');from topics import T
J={c['id']:c for c in json.load(open('/home/claude/shogi/web/joseki.json'))}
for t in T:
    for x in t['e']:
        m=x['mv']
        if isinstance(m,tuple):x['jo']=m[0];x['mv']=J[m[0]]['mv'][:m[1]]
        else:x['mv']=m.split()
json.dump(T,open('/home/claude/evo/topics.json','w'),ensure_ascii=False)
json.dump([dict(id=t['id']+str(i),s=x['s'],mv=x['mv'])for t in T for i,x in enumerate(t['e'])],open('/tmp/tl.json','w'))
