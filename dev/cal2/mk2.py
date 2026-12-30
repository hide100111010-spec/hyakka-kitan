import re
A=open('/home/claude/shogi/web/app.js').read()
def g(p):
    m=re.search(p,A,re.S|re.M);assert m,p;return m.group(0)
o=[g(r'^const pk=[^\n]*'),g(r'^const wpick=[^\n]*'),g(r'^const hkey=[^\n]*'),g(r'^function xN\(.*?return v;\}'),g(r'^const dbCap=[^\n]*'),g(r'^function dbMv.*?return o;\}'),g(r'^const dbSort=[^\n]*')]
pre="const{jhash}=require(W+'jis.js'),JD=J('jdb.json'),KW=J('kdb.json'),KE=J('ken.json'),xM=new Map(),xLnM=new Map(),xLn=()=>xLnM,kingBad=S.kingBad,RFU=S.RFU,isFuri=S.isFuri;const xNode=p=>JD.P[jhash(pk(p))]||null;\n"
m=open('m.js').read()
def r(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a);m=m.replace(a,b)
r("const[,,pt",pre+"\n".join(o)+"\nconst[,,pt")
r("low=[0,0],res=0","low=[0,0],sd=Math.random()*1e9|0,res=0")
r("nds=0,nc=0;","nds=0,nc=0,dn=0;")
r("   if(m==null){const lv=","""   if(m==null&&v[1]=='D'&&!p.check()&&i<dbCap(L,sd)){const G=dbMv(p,L,new Set(lg));if(G.length){const f=G[wpick(G.map(x=>x[1]))][0],q=[f,...G.sort((a,b)=>b[1]-a[1]).map(x=>x[0]).filter(m=>m!=f)].slice(0,3);E.set(P0,mv);const a=E.go(8000,1)[0].sc;for(const x of q){E.set(P0,mv);E.e.push(x);const l=E.go(8000,1);if(a-(l.length?-l[0].sc:31999)<100){m=x;b=a;dn++;break;}}}}
   if(m==null){const lv=""")
r("const c=S.openMoves(bk,p,me,mv,new Set(lg)).slice(0,4)","const c0=S.openMoves(bk,p,me,mv,new Set(lg)),c=(v[1]=='D'&&i<dbCap(L,sd)?dbSort(c0,p,L,new Set(lg),bk):c0).slice(0,4)")
r("v[0]=='t'?+v.slice(1):0","3.6")
r("Math.round(nds/(nc||1)),id]","Math.round(nds/(nc||1)),id,dn]")
open('m2.js','w').write(m)
t=open('s.py').read().replace("L,v,r,n,nd,i=json","L,v,r,n,nd,i,*dn=json").replace("d[2]+=nd","d[2]+=dn[0] if dn else 0").replace("nd//n","round(nd/n,1)").replace("読み","DBの手")
open('s2.py','w').write(t)
