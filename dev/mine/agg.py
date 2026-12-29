import numpy as np,sys,json,math,pickle
from form import dec
D=[np.load(f'f{y}.npz')for y in sys.argv[1:]];K,Z,P,I,Y,S=[np.concatenate([d[c]for d in D])for c in'KZPIYS']
c=K>>35;Z=Z.astype(np.float64)
for y in np.unique(Y):
    for u in(0,1):
        for m in range(4):
            w=(Y==y)&(S==u)&(c==m)
            if w.any():mu=Z[w].mean();Z[w]-=mu;print(y,u,m,int(w.sum()),round(mu,3))
o=np.argsort(K,kind='stable');K,Z,P,I,Y=K[o],Z[o],P[o],I[o],Y[o];b=np.flatnonzero(np.r_[True,K[1:]!=K[:-1],True]);O=[]
for a,e in zip(b[:-1],b[1:]):
    n=e-a
    if n<50:continue
    z=Z[a:e];p=P[a:e];up,ix,cn=np.unique(p,return_inverse=True,return_counts=True);sm=np.bincount(ix,z)/cn;w=np.minimum(cn,20);t=cn>=2
    # 対局者ごとに均した上乗せと、その誤差
    pm=(sm*w).sum()/w.sum();dv=((w*(sm-pm))**2).sum()**.5/w.sum()
    C,q=dec(int(K[a]));O.append(dict(c=C,q=q,n=int(n),m=round(z.mean(),3),se=round(z.std()/math.sqrt(n),3),np=len(up),pm=round(pm,3),pse=round(dv,3),pos=int((sm[t]>0).sum()),pt=int(t.sum()),i=round(float(I[a:e].mean()),1),y={int(k):int(v)for k,v in zip(*np.unique(Y[a:e],return_counts=True))}))
json.dump(O,open('form.json','w'));print('形',len(O))
