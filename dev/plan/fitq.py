import json,glob,numpy as np,sys
X=[]
for f in glob.glob('q?.jsonl'):
    for l in open(f):X.append(json.loads(l))
K=12
def mat(S):
    n=len(S);F=np.zeros((n,K,12));M=np.zeros((n,K),bool);y=np.zeros(n,int)
    for i,s in enumerate(S):
        a=np.array(s[5]);F[i,:len(a)]=a;M[i,:len(a)]=1;y[i]=s[4]
    return F,M,y
def fit(F,M,y,it=30,l2=5):
    w=np.zeros(12);w[0]=1
    for _ in range(it):
        u=F@w;u[~M]=-1e9;u-=u.max(1,keepdims=True);p=np.exp(u);p/=p.sum(1,keepdims=True)
        mu=np.einsum('nk,nkf->nf',p,F);g=(F[np.arange(len(y)),y]-mu).sum(0)-l2*(w-np.eye(12)[0]);Hs=np.einsum('nk,nkf,nkg->fg',p,F,F)-mu.T@mu+l2*np.eye(12);w=w+np.linalg.solve(Hs,g)
    return w,np.sqrt(np.diag(np.linalg.inv(Hs)))
def ll(F,M,y,w):
    u=F@w;u[~M]=-1e9;m=u.max(1,keepdims=True);return -(u[np.arange(len(y)),y]-m[:,0]-np.log(np.exp(u-m).sum(1))).mean(),(u.argmax(1)==y).mean()
nm=['logP','同じ駒','前の駒続き','近い場所','同じ狙い','元へ戻る','狙いへ行く','直前の近く','読み筋どおり','読み筋(応手違い)','損','最善']
tr=[s for s in X if s[0]%4<2];te=[s for s in X if s[0]%4>=2]
for t,c in [('全体',lambda s:1),('R<1200',lambda s:s[1]<1200),('1200-1800',lambda s:1200<=s[1]<1800),('1800-',lambda s:s[1]>=1800),('序盤<40',lambda s:s[2]<40),('中盤40-80',lambda s:40<=s[2]<80),('終盤80-',lambda s:s[2]>=80)]:
    a,b=[s for s in tr if c(s)and not s[3]],[s for s in te if c(s) and not s[3]];A,B=mat(a),mat(b);w0=np.eye(12)[0];w,se=fit(*A)
    print(t,len(a),'誤差 前 %.4f 一致 %.3f → 後 %.4f 一致 %.3f'%(*ll(*B,w0),*ll(*B,w)));print('   ',' '.join(f'{n}{x:+.2f}±{e:.2f}' for n,x,e in zip(nm,w,se)))
