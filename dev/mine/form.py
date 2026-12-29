# 駒組みの形ごとに、レート差・先後・戦型から予想される勝率を、実際にどれだけ上回ったかを調べる
import pickle,sys,collections,json,math
sys.path[:0]=['/home/claude/net/trend','/home/claude/li'];import jo,numpy as np
from sen import ST
from multiprocessing import Pool
CO=['ii','if','fi','ff']
def g1(a):
    na,nb,ra,rb,res,mv=a;b=ST[:];h=[[0]*9,[0]*9];seen=[{},{}]
    for i,m in enumerate(mv):
        u=i&1;jo.step(b,h,u,m)
        if i<17 or i>66:continue
        q=[];R=None
        for s,v in enumerate(b):
            if v and v>>4==u:
                t=v&15
                if t in(4,7,8):q.append((t,80-s if u else s))
                elif t==6:R=80-s if u else s
        if len(q)!=5 or R is None:continue
        q.sort()
        if[x[0]for x in q]!=[4,4,7,7,8]:continue
        try:eo=b.index(6|(u^1)<<4)
        except ValueError:continue
        ek=next((s for s,v in enumerate(b)if v==(8|(u^1)<<4)),None)
        if ek is None:continue
        er=(eo if u else 80-eo)//9;ek=(ek if u else 80-ek)//9;mk=q[-1]
        if q[-1][0]!=8:mk=max(q)
        mr=R//9;mkf=mk[1]//9
        # 振り飛車は「飛車が左・玉が右」、居飛車は「飛車が2筋か1筋・玉が5筋より左」だけを数える
        M='f'if mr>=4 and mkf<=3 else'i'if mr<=2 and mkf>=4 else'';Eo='f'if er>=4 and ek<=3 else'i'if er<=2 and ek>=3 else''
        if not M or not Eo:continue
        k=(M=='f')*2+(Eo=='f')
        for x in q:k=k<<7|x[1]
        if k not in seen[u]:seen[u][k]=i
    return na,nb,ra,rb,res,[(list(x),list(x.values()))for x in seen]
def dec(k):
    s=[]
    for _ in range(5):s.append(k&127);k>>=7
    return CO[k],s[::-1]
if __name__=='__main__':
    K=[];Z=[];P_=[];I=[];YR=[];SD=[];names={};MINN=60
    for y in map(int,sys.argv[1:]):
        R=pickle.load(open(f'a{y}.pkl','rb'))
        with Pool(2)as P:
            for na,nb,ra,rb,res,F in P.imap_unordered(g1,R,300):
                e=1/(1+10**((rb-ra)/400))
                for u in(0,1):
                    p=names.setdefault((na,nb)[u],len(names));z=(res-e)*(1-2*u);n=len(F[u][0]);K+=F[u][0];I+=F[u][1];Z+=[z]*n;P_+=[p]*n;YR+=[y]*n;SD+=[u]*n
        K=[np.array(K,dtype=np.int64)] if False else K
        print(y,len(R),len(K),flush=True);del R
        np.savez(f'f{y}.npz',K=np.array(K,np.int64),Z=np.array(Z,np.float32),P=np.array(P_,np.int32),I=np.array(I,np.int8),Y=np.array(YR,np.int16),S=np.array(SD,np.int8));K=[];Z=[];P_=[];I=[];YR=[];SD=[]
    pickle.dump(names,open('names.pkl','wb'))
