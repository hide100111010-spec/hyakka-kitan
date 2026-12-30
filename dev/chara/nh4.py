# 頭の1枚を仕上げる: 前髪の影・髪ごしの目と眉・やわらかな光
import numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter,shift
def finish(A,F,E,g=1):
    """A: 髪と顔 F: 顔だけ E: 目と眉だけ（全部 2倍の大きさ・RGBA）"""
    a=np.asarray(A).astype(np.float32)/255;f=np.asarray(F).astype(np.float32)/255;e=np.asarray(E).astype(np.float32)/255
    d=np.abs(a[...,:3]-f[...,:3]).max(-1);hair=((d>.02)|(f[...,3]<.5))&(a[...,3]>.05);hair=hair.astype(np.float32)
    hs=gaussian_filter(hair,.8);skin=(f[...,3]>.9)*(1-hs)
    # 前髪が落とす影
    sh=gaussian_filter(shift(hair,(17,5),order=0),4)*skin;c=a[...,:3].copy()
    tone=np.array([.90,.66,.72]);c=c*(1-sh[...,None]*.62)+c*tone*sh[...,None]*.62
    # 前髪の先に、下の肌の色を少し透かす
    H,W=hair.shape;un=hs*(f[...,3]>.9)*np.clip(gaussian_filter(skin,16)*2.4,0,1);c=c*(1-un[...,None]*.22)+f[...,:3]*un[...,None]*.22
    # 髪ごしに目と眉を見せる
    k=(e[...,3]*hs*.46)[...,None];c=c*(1-k)+e[...,:3]*k
    # 光: 明るいところをにじませ、上から暖かく、下は涼しく
    al=a[...,3];L=(c*al[...,None]);b=np.stack([gaussian_filter(np.clip(L[...,i]-.62,0,1),9) for i in range(3)],-1);c=1-(1-c)*(1-np.clip(b*.55*g,0,1))
    y=np.linspace(0,1,H)[:,None,None];w=np.array([1.035,1.005,.985])*(1-y)+np.array([.975,.985,1.04])*y;c=c*w
    m=c.mean(-1,keepdims=True);c=m+(c-m)*1.10;c=np.clip(c,0,1);c=c+(c*c*(3-2*c)-c)*.16
    # ふちの光（左上から）
    ed=np.clip(al-shift(gaussian_filter(al,1.2),(5,5),order=1,cval=0),0,1)*hs;c=1-(1-c)*(1-ed[...,None]*np.array([.42,.38,.46]))
    o=np.concatenate([np.clip(c,0,1),al[...,None]],-1);return Image.fromarray((o*255).astype(np.uint8))
