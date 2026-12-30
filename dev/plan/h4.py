import json,glob,numpy as np
d=np.array([json.loads(l) for f in glob.glob('l?.jsonl') for l in open(f)])
for a,b in((0,900),(900,1200),(1200,1500),(1500,1800),(1800,2100),(2100,2600)):
    x=d[(d[:,0]>=a)&(d[:,0]<b)]
    if len(x)<30:continue
    s='%d-%d %d局面 '%(a,b,len(x))
    for i,n in((3,'人'),(4,'今のAI'),(5,'基準AI')):s+=' %s 損%.4f±%.4f 最善%.0f%% 悪手%.1f%% 大悪手%.1f%%|'%(n,x[:,i].mean(),x[:,i].std()/len(x)**.5,100*(x[:,i]<=.002).mean(),100*(x[:,i]>=.1).mean(),100*(x[:,i]>=.2).mean())
    print(s)
