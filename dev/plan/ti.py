import json,glob,numpy as np
wq=lambda v:1/(1+np.exp(-np.clip(np.array(v,float),-6000,6000)/540))
def rows(k):
    o=[]
    for gi,l in enumerate(x for f in sorted(glob.glob(f't_{k}?.jsonl')) for x in open(f)):
        R,me,v,tm=json.loads(l);q=wq(v);ls={}
        for j in range(len(q)-1):
            if (j+10)%2==me:ls[j]=max(0,q[j]-(1-q[j+1]))
        for j in ls:
            if j-2 not in ls or j-4 not in ls:continue
            o.append((gi,R,j+10,q[j],ls[j],ls[j-2],ls[j-4],tm[j] if tm else 0,tm[j-2] if tm else 0))
    return np.array(o)
D={k:rows(k) for k in 'ha'}
for k,n in(('h','人'),('a','AI')):
    d=D[k];d=d[(d[:,3]>.08)&(d[:,3]<.92)];print(n,'手',len(d),'平均損 %.4f'%d[:,4].mean())
    for nm,c in(('直前が普通(<3%)',d[:,5]<.03),('直前に小ミス(3-10%)',(d[:,5]>=.03)&(d[:,5]<.1)),('直前に悪手(10-20%)',(d[:,5]>=.1)&(d[:,5]<.2)),('直前に大悪手(20%+)',d[:,5]>=.2),('2手前に悪手(10%+)',(d[:,6]>=.1)&(d[:,5]<.03))):
        x=d[c]
        # 局面の勝率と手数をそろえた基準: 直前が普通の手の平均
        b=d[d[:,5]<.03];qb=lambda z:np.digitize(z[:,3],[.2,.35,.5,.65,.8])*3+np.digitize(z[:,2],[40,80]);B=np.array([b[qb(b)==i][:,4].mean() if (qb(b)==i).sum()>20 else np.nan for i in range(18)]);e=B[qb(x)];ok=~np.isnan(e)
        r=x[ok][:,4].mean()/e[ok].mean();se=x[ok][:,4].std()/np.sqrt(ok.sum())/e[ok].mean();print('  ',nm,ok.sum(),'損の倍率 %.2f±%.2f'%(r,se),'悪手率 %.3f'%(x[:,4]>=.1).mean(),'時間 %.1f'%np.median(x[:,7]))
