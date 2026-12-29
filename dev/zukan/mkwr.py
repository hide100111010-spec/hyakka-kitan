import json
W='/home/claude/shogi/web/';D='/home/claude/zk/'
H=json.load(open(D+'hum.wr.json'));A=[json.load(open(D+f'ai{y}.wr.json'))for y in(2022,2024,2026)]
Z={z['n']for z in json.load(open(W+'zukan.json'))};K={}
for n in set(H['C'])|{k for a in A for k in a['C']}:
    if n not in Z and n not in('中飛車',):print('図鑑にない',n)
    a=[sum(x['C'].get(n,[0]*4)[i]for x in A)for i in range(4)];K[n]=[round(v)for v in H['C'].get(n,[0]*4)+a]
t=[sum(x['T'][i]for x in A)for i in(0,1)]
json.dump(dict(h=[H['T'][0],round(100*H['T'][1]/H['T'][0],1)],a=[t[0],round(100*t[1]/t[0],1)],k=K),open(W+'wr.json','w'),ensure_ascii=False,separators=(',',':'));print(len(K),t)
print('データなし',[z for z in Z if z not in K][:60])
