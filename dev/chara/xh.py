exec(open('/tmp/common3.py').read())
import os,time
OUT='/home/claude/art/nh/';os.makedirs(OUT,exist_ok=True)
CW,CH=480,769;BOX=[60,-90,680,1089.4];SW,SH=640,536;MS=list(MO)
async def main():
    ids=sys.argv[1].split(',')
    async with async_playwright() as p:
        b=None;E={}
        for n,i in enumerate(ids):
            t=time.time()
            if n%2==0:
                if b:await b.close()
                b,pg=await page(p)
            await pg.evaluate("i=>prep(i)",i);await pg.evaluate("trimBody()");await pg.evaluate("i=>build(i,CH_[i].c)",i)
            S=Image.new('RGBA',(CW*4,CH*3));B=Image.new('RGBA',(SW*4,SH*3));E[i]=[]
            for j,m in enumerate(MS):
                await pg.evaluate("o=>pose(o)",dict(MO[m],ry=.22))
                await pg.evaluate("([w,h,b])=>setCam(w,h,b)",[CW*2,CH*2,BOX]);await pg.evaluate("nclip(1);nvis(1,1,0);vis(k=>k=='body'?2:k=='face'?1:0)")
                S.paste(im(await pg.evaluate("snap()")).resize((CW,CH),Image.LANCZOS),(j%4*CW,j//4*CH))
                await pg.evaluate("([w,h,b])=>setCam(w,h,b)",[1600,2000,None]);E[i].append(await pg.evaluate("eyesArt()"))
                await pg.evaluate("nclip(0);nvis(1,0,1);vis(k=>0)");c=im(await pg.evaluate("snap()"));B.paste(c.crop((0,660,1600,2000)).resize((SW,SH),Image.LANCZOS),(j%4*SW,j//4*SH))
            S.save(f'{OUT}h-{i}.webp',quality=82,method=5,alpha_quality=90);B.save(f'{OUT}hb-{i}.webp',quality=78,method=5,alpha_quality=86);json.dump(E[i],open(f'{OUT}{i}.json','w'))
            print(i,os.path.getsize(f'{OUT}h-{i}.webp')//1000,os.path.getsize(f'{OUT}hb-{i}.webp')//1000,E[i][0],round(time.time()-t),flush=True)
        await b.close()
asyncio.run(main())
