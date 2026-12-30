exec(open('/tmp/common3.py').read())
import os,time;sys.path.insert(0,'/tmp');from nh4 import *
OUT='/home/claude/art/nh2/';os.makedirs(OUT,exist_ok=True)
CW,CH=480,769;BOX=[60,-90,680,1089.4];SW,SH=640,536;MS=list(MO);BR="(k,n)=>/Brow|Eyeline|Eyelash|EyeIris|EyeHigh|EyeWhite/i.test(n)?1:0"
def fb(i):
    """後ろ髪: 色味を前と合わせ、下へいくほど少し深く"""
    a=np.asarray(i).astype(np.float32)/255;c=a[...,:3];m=c.mean(-1,keepdims=True);c=np.clip(m+(c-m)*1.10,0,1);c=c+(c*c*(3-2*c)-c)*.16;y=np.linspace(0,1,a.shape[0])[:,None,None];c=c*(np.array([.95,.95,1.0])*(1-y)+np.array([1.0,1.0,1.02])*y);return Image.fromarray((np.concatenate([np.clip(c,0,1),a[...,3:]],-1)*255).astype(np.uint8))
async def main():
    ids=sys.argv[1].split(',')
    async with async_playwright() as p:
        b=None
        for n,i in enumerate(ids):
            t=time.time();av=len(i)==1
            if n%2==0:
                if b:await b.close()
                b,pg=await page(p)
            sn=lambda:pg.evaluate("snap()")
            if av:
                f,c=H[i];ml=i in'cmf';o={**c,'eye':[c['eye'][0]+(.02 if ml else .05),c['eye'][1]+(.03 if ml else .06)],'fw':[.02,-.02,-.04,.12] if ml else [.03,-.025,-.06,.24],'ml':ml,'blush':c.get('blush',.12)}
                await pg.evaluate("([k,u,o])=>loadH(k,u,o)",[i,f'm/{f}.vrm',o]);await pg.evaluate("trimBody()")
            else:
                await pg.evaluate("i=>prep(i)",i);await pg.evaluate("trimBody()");await pg.evaluate("i=>build(i,CH_[i].c)",i)
            S=Image.new('RGBA',(CW*4,CH*3));B=Image.new('RGBA',(SW*4,SH*3));M=Image.new('RGB',(CW*2,(CH>>1)*3));E=[]
            for j,m in enumerate(MS):
                await pg.evaluate("o=>pose(o)",dict(MO[m],ry=.22));await pg.evaluate("([w,h,b])=>setCam(w,h,b)",[CW*2,CH*2,BOX])
                if av:await pg.evaluate("clipHair(1);vis(k=>k=='body'?2:k=='cloth'?0:1)")
                else:await pg.evaluate("nclip(1);nvis(1,1,0);vis(k=>k=='body'?2:k=='face'?1:0)")
                A=im(await sn())
                if av:await pg.evaluate("vis(k=>k=='body'?2:k=='face'?1:0)")
                else:await pg.evaluate("nvis(0,0,0)")
                F=im(await sn());await pg.evaluate(f"vis({BR})");Y=im(await sn());
                if i=='kagari':
                    await pg.evaluate("vis(k=>k=='body'?2:k=='face'?1:0);nvis(0,1,0)");Dm=np.asarray(im(await sn())).astype(int);Fm=np.asarray(F).astype(int);mk=(np.abs(Dm-Fm).max(-1)>8);y_=np.asarray(Y).copy();y_[...,3]=np.where(gaussian_filter(mk.astype(float),2)>.05,0,y_[...,3]);Y=Image.fromarray(y_)
                X=finish(A,F,Y).resize((CW,CH),Image.LANCZOS);S.paste(X,(j%4*CW,j//4*CH))
                if av:
                    await pg.evaluate("vis((k,n)=>/EyeIris/.test(n)?1:0)");q=np.asarray(im(await sn())).astype(float)/255;I=q[...,3];a=np.asarray(A).astype(float)/255;f=np.asarray(F).astype(float)/255
                    hr=((np.abs(a[...,:3]-f[...,:3]).max(-1)>.02)|(f[...,3]<.5))&(a[...,3]>.05);hr=gaussian_filter(hr.astype(float),.8);ir=gaussian_filter(I*(np.abs(q[...,:3]-f[...,:3]).max(-1)<.10),.8)*(1-hr);hr=hr*(1-I*.4)
                    M.paste(Image.fromarray((np.stack([hr,ir,hr*0],-1)*255).astype(np.uint8)).resize((CW//2,CH>>1),Image.LANCZOS),(j%4*(CW//2),j//4*(CH>>1)))
                await pg.evaluate("([w,h,b])=>setCam(w,h,b)",[1600,2000,None]);E.append([] if av else await pg.evaluate("eyesArt()"))
                if av:await pg.evaluate("clipHair(0);vis(k=>k=='hair'?1:0)")
                else:await pg.evaluate("nclip(0);nvis(1,0,1);vis(k=>0)")
                c=im(await sn());B.paste(fb(c.crop((0,660,1600,2000)).resize((SW,SH),Image.LANCZOS)),(j%4*SW,j//4*SH))
            S.save(f'{OUT}h-{i}.webp',quality=84,method=5,alpha_quality=90);B.save(f'{OUT}hb-{i}.webp',quality=78,method=5,alpha_quality=86);json.dump(E,open(f'{OUT}{i}.json','w'))
            if av:M.save(f'{OUT}h-{i}-m.webp',quality=80,method=5)
            print(i,os.path.getsize(f'{OUT}h-{i}.webp')//1000,os.path.getsize(f'{OUT}hb-{i}.webp')//1000,E[0],round(time.time()-t),flush=True)
        await b.close()
asyncio.run(main())
