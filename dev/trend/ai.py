# floodgate の集計結果 r.pkl から、流行ページの「将棋AI同士」の表と要点を作る
import pickle,json,numpy as np,datetime
R=pickle.load(open('/home/claude/fg/r.pkl','rb'))
def cat(z):
    a,b=z[0];f=z[1]
    if f[0]and f[1]:return'相振り飛車'
    if f[0]:return'先手の振り飛車'
    if f[1]:return'後手の振り飛車'
    for k,n in(('yoko','横歩取り'),('kaku','角換わり'),('ai','相掛かり'),('ibi','雁木・右玉・右四間など'),('yagura','矢倉')):
        if k in(a,b):return n
    return'その他'
S=[(cat(x[7]),x[5],x[0])for x in R if min(x[1],x[2])>=3500 and abs(x[1]-x[2])<200];n=len(S)
if n<3000:raise SystemExit('局数が少ないので更新しない: %d'%n)
row=[]
for k in{c for c,_,_ in S}-{'その他','相振り飛車'}:
    v=[w for c,w,_ in S if c==k]
    if len(v)>=300:row.append([k,round(100*len(v)/n,1),round(100*float(np.mean(v)))])
row.sort(key=lambda a:-a[1]);w={a[0]:a[2]for a in row};p={a[0]:a[1]for a in row};al=round(100*float(np.mean([x[1]for x in S])))
Y=open('/home/claude/fg/year').read().strip()
A=dict(tb=dict(t=f'{Y}年のfloodgate（強い将棋AI同士の{n:,}局）',r=row,s='対局場の点数が両者3500以上で、差が200未満の対局だけを数えました。引き分けは0.5勝です。表にない戦型もあります。振り飛車は一部のAIに偏っているので、参考程度に見てください。'),cards=[])
A['cards'].append([f'いちばん多いのは{row[0][0]}',f'強いAI同士の{row[0][1]:.0f}%が{row[0][0]}で、{row[1][0]}の{row[1][1]:.0f}%が続きます。'])
A['cards'].append([f'先手が{al}%勝つ','AI同士では先手がかなり有利です。'+(f'後手から見ると、角換わりの勝率は{100-w["角換わり"]}%ですが、相掛かりでは{100-w["相掛かり"]}%です。後手が角換わりを受けて立つには、深い準備がいることがわかります。' if w.get('角換わり',0)-w.get('相掛かり',0)>=5 else '')])
json.dump(A,open('/home/claude/li/ai.json','w'),ensure_ascii=False);print(json.dumps(A,ensure_ascii=False,indent=0))
