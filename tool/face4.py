# 顔のまわりを切り出し、同じものを2×2に並べる。位置は ref/faces.json に残す
import sys,json,os,numpy as np
from PIL import Image
J='ref/faces.json';M=json.load(open(J)) if os.path.exists(J) else {}
for k in sys.argv[1:]:
    im=Image.open(f'out/{k}-norm.jpg').convert('RGB');a=np.asarray(im).astype(int)
    fg=~((a[...,1]>150)&(a[...,1]-a[...,0]>70)&(a[...,1]-a[...,2]>70))
    rows=np.where(fg.sum(1)>25)[0];y0=max(0,int(rows[0])-30)
    band=fg[y0+350:y0+650];xs=np.where(band.sum(0)>150)[0];cx=int((xs[0]+xs[-1])//2)
    x0=min(max(0,cx-512),im.width-1024);c=im.crop((x0,y0,x0+1024,y0+1024))
    o=Image.new('RGB',(2048,2048));[o.paste(c,(i%2*1024,i//2*1024)) for i in range(4)]
    o.save(f'ref/{k}-f4.jpg',quality=94);M[k]=[x0,y0];o.resize((400,400)).save(f'/tmp/f4-{k}.png')
json.dump(M,open(J,'w'))
