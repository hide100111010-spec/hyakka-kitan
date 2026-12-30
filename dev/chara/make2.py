exec(open('/tmp/common.py').read())
import numpy as np,os,subprocess,struct;sys.path.insert(0,'/home/claude/cos')
import run
from sp2 import S2;D0=None
D={k:{} for k in S2}
if 0:D=json.loads(subprocess.check_output(['node','-e',"const {IT}=require('/home/claude/shogi/web/items.js');console.log(JSON.stringify(Object.fromEntries(Object.values(IT.cos).map(e=>[e.id,e.d]))))"]))
OUT='/home/claude/cos/out';os.makedirs(OUT,exist_ok=True);W,HH=1000,1250
mixc=lambda a,b,t:mix0(run.X(a),run.X(b),t)
mix0=lambda a,b,t:'#'+''.join('%02x'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(1,3,5))
# 柄と帯の指定（既定の上書き）
EX={'k_yozakura':dict(ob='#b8862c',cd='#c8324a',eri='#3a1230'),'k_tsubaki':dict(ob='#1c1a26',cd='#f0c860',eri='#f4e6cc'),'k_pink':dict(ob='#6a2a5a',cd='#f6d36a'),'k_blue':dict(p='kiku',f1='#ffffff',f2='#5a78d8',ob='#2c3f86',cd='#f6d36a',lf='#4a78a8'),'k_mon':dict(ob='#8a94ae',cd='#e8e4d8',obp='sj',eri='#22304f'),'k_sumi':dict(ob='#c9b27a',cd='#3a2a20',obp='sj',eri='#2d343f'),'k_keiko':dict(p='none',ob='#26345c',cd='#26345c',eri='#f4f0e4'),'k_wakaba':dict(ob='#c05a3a',cd='#f4e6b0'),'k_kinaga':dict(ob='#22304a',cd='#d8c9a8',obp='sj',eri='#4a3426'),'k_ichi':dict(ob='#d8743a',cd='#f0ede0'),'k_fuji':dict(p='kiku',f1='#fff4d0',f2='#9a5ac8',lf='#5a8a6a',ob='#4b3570',cd='#ffd86a'),
'k_asa':dict(ob='#2a4a6a',cd='#ffe0a0'),'k_ya':dict(ob='#7a1f3a',cd='#ffe0a0'),'k_nami':dict(ob='#d8a040',cd='#c8324a'),'k_momiji':dict(ob='#7a1f1f',cd='#f0c850'),'k_yuki':dict(ob='#3a5a96',cd='#ffffff'),'k_uroko':dict(ob='#54304a',cd='#f0b0c8'),'k_hanabi':dict(ob='#c8324a',cd='#ffe070'),'k_koma':dict(ob='#8a2a2a',cd='#ffe070'),'k_tsuta':dict(ob='#c8982a',cd='#a8242e')}
def spec(i,d):
    if i in S2:return S2[i]
    f=d.get('f','kimono');k=[run.X(z) for z in d.get('k',['#888888','#888888'])];d={**d,**({'i':[run.X(z) for z in d['i']]} if 'i' in d else {})};e=EX.get(i,{})
    if i=='miko':return'miko',dict(BASE='#fdfcfa',ERI='#fbfaf6',HAN='#d8303a',HAKA='#d0282f',LIN='#d8505a'),{},{}
    if f=='kimono':return f,dict(BASE=k[0],ERI=e.get('eri',d['c2']),HAN='#fffdf8',LIN=mixc(d['c2'],'#a04858',.4),OBI=e.get('ob','#c9a24a'),CORD=e.get('cd','#d8405a')),{0:(e.get('p',d.get('p','none')),k,d.get('pc','#fff'),e),1:(e.get('obp','kikko'),[e.get('ob','#c9a24a')]*2,mixc(e.get('ob','#c9a24a'),'#ffe9b0',.55),{},True)},{}
    if f=='haori':return f,dict(BASE=d['i'][1],ERI=d['i'][1] if i!='k_ginga' else '#8f6fe0',HAN='#fffdf8',HAO=k[0],LACE=d.get('e',k[1]),LIN=mixc(d['c2'],'#803040',.3),OBI=d['c2'],CORD=d.get('h','#f4f0e6')),{0:(d.get('p','none'),k,d['pc'],{'f1':'#fff'}),1:('kikko',[d['c2']]*2,mixc(d['c2'],'#fff0c0',.5),{},True)},{}
    if f=='suit':return f,dict(BASE=k[0],ERI={'s_white':'#f4f4fa','s_kuro':'#3b3644'}.get(i,k[0]),TIE=d['c2']),{0:('shima',[k[0],k[1]],{'s_navy':'#ffffff10','s_kuro':'#ffffff08'}.get(i,'#a0a4b818'),{})},{1:1,2:1}
    if f=='gakuran':return'gaku',dict(BASE=k[0],ERI=k[0],GOLD=d['c2'] if i=='gaku' else '#f0c040'),({0:('reiso',k,'#fff',{})} if i=='g_rei' else {}),{}
    if f=='armor':return f,dict(BASE='#33283a' if i!='a_kin' else '#5a1520',PLATE=k[0],LACE=d['c2'],ERI='#e8e0cc' if i!='a_kuro' else '#8a1f2a',GOLD='#f2c650'),{},{}
    if f=='ninja':return f,dict(BASE=k[0],ERI=k[1] if i=='n_kuro' else '#8f9ac0',HAN='#d8d4e4',LACE='#8a86a0' if i=='n_kuro' else '#dfe4f4',SCARF=d.get('h','#c02838'),OBI=d.get('h','#a3202c'),CORD='#fff'),{1:('sj',[d.get('h','#a3202c')]*2,'#ffffff30',{},True)},{}
    if f=='gear':
        import gear;c,o=gear.P[i];o=dict(o);t={}
        if i=='g_madou':o[9]=1;t={0:('hoshi',['#2a2058','#1a1238'],'#ffe9a8',{})}
        return'gear',c,t,o
    if f=='santa':return f,dict(BASE=k[0],OBI='#2a2024'),{},{}
NAT={'p_gray':('m',dict(mode='mul',k=['#b4b8c6','#9298aa'])),'p_green':('m',dict(mode='mul',k=['#6cc492','#48a070'])),'p_hoshi':('m',dict(mode='pat',k=['#fff','#fff'],pt=('hoshi',['#4a4fa8','#4a4fa8'],'#fff',{}))),'j_red':('c',dict(mode='duo',logo=1,k=['#e8464c','#8a1a26','#ffffff',1])),'j_navy':('c',dict(mode='duo',logo=1,k=['#3a62b8','#1e2f5c','#ffd24a',1])),
'd_bara':('v',dict(mode='hue',map=[[.80,1.01,.955,2.3],[.02,.14,.95,1.0]])),'d_wine':('d',dict(mode='hue',map=[[.45,.92,.955,1.25],[.92,1.01,.965,1.1],[0,.04,.965,1.1]])),'d_yoru':('d',dict(mode='hue',map=[])),'d_niji':('v',dict(mode='pat',k=['#ffffff','#ffffff'],pt=('niji',['#ffb3dc','#9fd0ff'],'#ffffff',{})))}
def dep(b,w,h):
    a=np.frombuffer(base64.b64decode(b),'u1').reshape(h,w,4)[::-1].astype('f8');a=a/255;z=a@np.array([255/256,255/256/256,255/256/65536,1/16777216]);z=np.where((a[...,0]>.999)&(a[...,1]>.999),1,z);n,f=2.4,3.8;return np.where(z>=.9999,9,(n*f)/(f-z*(f-n)))
async def main():
    only=sys.argv[1].split(',') if len(sys.argv)>1 else list(D);bods=sys.argv[2] if len(sys.argv)>2 else 'FM'
    async with async_playwright() as p:
        b,pg=await page(p);tp=await b.new_page();await tp.goto('file:///home/claude/cos/pat.html');sk={}
        for bd,k in(('F','e'),('M','m')):
            fn=f'{OUT}/skin_{bd}.npy'
            if not os.path.exists(fn):
                await setup(pg,k,W,HH);await pg.evaluate("o=>pose(o)",dict(ry=.22));await pg.evaluate("vis((k)=>k=='body'?1:0)");np.save(fn,dep(await pg.evaluate("depth()"),W,HH).astype('f4'))
            sk[bd]=np.load(fn)
        for i in only:
            if len(sys.argv)<2:
                bods=''.join(b_ for b_ in 'FM' if not os.path.exists(f'{OUT}/{i}_{b_}_h.png'))
                if not bods:continue
            d=D[i];r={}
            if i in NAT:
                hk,sp=NAT[i];sp=dict(sp)
                if 'pt' in sp:sp['pat']=await tp.evaluate("a=>tex(...a)",list(sp['pt']))
                await setup(pg,hk,W,HH)
                await pg.evaluate("s=>dye(s)",sp);nm='M' if hk in 'cmf' else 'F'
                for bd in bods:
                    s=1 if bd==nm else (.86 if bd=='F' else 1.17);CF=json.load(open('/tmp/posecf.json'))
                    if bd=='M':CF['L'][0:2]=[[.232,-.45,.03],[.42,-.2,-1]];CF['R'][0:2]=[[-.222,-.45,.03],[-.42,-.2,-1]]
                    CF['L'][0]=[x/s for x in CF['L'][0]];CF['R'][0]=[x/s for x in CF['R'][0]]
                    await pg.evaluate("s=>scaleAll(s)",s);await pg.evaluate("c=>{arm('left',...c.L);arm('right',...c.R);hands(c.h);}",CF);await pg.evaluate("o=>pose(o)",dict(ry=.22));await pg.evaluate("vis((k)=>k=='cloth'?1:0)");r[bd]=(im(await pg.evaluate("snap()")),dep(await pg.evaluate("depth()"),W,HH))
            else:
                f,c,tx,op=spec(i,d);tt={}
                for z,a in tx.items():
                    u=await tp.evaluate("a=>tex(...a)",list(a));fn=f'/tmp/ct_{i}_{z}.raw';open(fn,'wb').write(im(u).tobytes());tt[z]=fn
                for bd in bods:r[bd]=run.build(i,f,bd,c,opt=op,tex=tt,size=(W,HH))
                for fn in tt.values():os.remove(fn)
                for bd in bods:
                    for x in('rgba','dep'):os.remove(f'/tmp/c_{i}_{bd}.{x}')
            for bd,(m,z) in r.items():
                A=np.asarray(m).copy();from scipy.ndimage import minimum_filter
                s0=sk[bd];hand=np.zeros_like(s0,bool);hand[500:875,188:517]=True;hs=np.where(hand&(s0<2.945),s0,9);ns_=np.where(s0>=2.945,s0,9);full=Image.fromarray(A).resize((800,1000),Image.LANCZOS);full.save(f'{OUT}/{i}_{bd}.png')
                for q,t,bias in(('f',ns_,.045),('h',hs,-.0005)):
                    n=minimum_filter(t,9);F=A.copy();F[...,3]=np.where((n<8)&(z<np.where(t<8,t,99)+bias),F[...,3],0);Image.fromarray(F).resize((800,1000),Image.LANCZOS).save(f'{OUT}/{i}_{bd}_{q}.png')
            print(i,flush=True)
        await b.close()
asyncio.run(main())
