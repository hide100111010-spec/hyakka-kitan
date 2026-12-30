import re,base64,subprocess,sys,os,json,numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
from songs import S
SR=44100;NN={'C':0,'Db':1,'D':2,'Eb':3,'E':4,'F':5,'Gb':6,'G':7,'Ab':8,'A':9,'Bb':10,'B':11};_J={};_C={}
SUS={'shakuhachi','flute','string_ensemble_1','tremolo_strings','cello','french_horn','choir_aahs'}
def smp(ins,m):
    m=int(np.clip(m,21,108));k=(ins,m)
    if k in _C:return _C[k]
    if ins not in _J:_J[ins]=dict(re.findall(r'"([A-G]b?\d)": "data:audio/mp3;base64,([^"]+)"',open(f'ins/{ins}.js').read()))
    nm=[n for n,v in NN.items() if v==m%12][0]+str(m//12-1);b=base64.b64decode(_J[ins][nm]);r=subprocess.run(['ffmpeg','-v','error','-i','pipe:0','-f','f32le','-ac','2','-ar',str(SR),'pipe:1'],input=b,capture_output=True).stdout
    x=np.frombuffer(r,'f4').reshape(-1,2).astype('f8');p=np.abs(x).max(1);i=np.argmax(p>p.max()*.02);x=x[max(0,i-60):];x=x/(np.sqrt((x[:int(SR*.5)]**2).mean())+1e-9)*.1;_C[k]=x;return x
rng=np.random.default_rng(7)
class Mix:
    def __init__(s,n):s.d=np.zeros((n,2));s.w=np.zeros((n,2));s.n=n
    def note(s,ins,t,m,dur,v,pan=0,send=.35,slide=0,vib=0,att=0,rel=.3):
        x=smp(ins,m);D=dur+rel;n=int(D*SR)
        if ins in SUS and n>len(x)*.75:# 伸ばす音は、中ほどをつないで延ばす
            a,b,f=int(.9*SR),int(min(2.3*SR,len(x)*.72)),int(.35*SR);y=x[:b].copy();w=np.linspace(0,1,f)[:,None]
            while len(y)<n:seg=x[a:b];y[-f:]=y[-f:]*np.sqrt(1-w)+seg[:f]*np.sqrt(w);y=np.concatenate([y,seg[f:]])
            x=y
        if slide or vib:
            tt=np.arange(n)/SR;c=-slide*np.exp(-tt/.045)+vib*np.sin(2*np.pi*5*tt)*np.clip((tt-.35)/.5,0,1);ph=np.cumsum(2**(c/1200));ph=ph[ph<len(x)-1];x=np.stack([np.interp(ph,np.arange(len(x)),x[:,k]) for k in(0,1)],1)
        x=x[:n].copy();n=len(x);r=min(int(rel*SR),n)
        if n>int(dur*SR):q=n-int(dur*SR);x[-q:]*=(np.cos(np.linspace(0,np.pi,q))*.5+.5)[:,None]
        else:x[-min(n,400):]*=np.linspace(1,0,min(n,400))[:,None]
        if att:a=min(int(att*SR),n);x[:a]*=np.linspace(0,1,a)[:,None]**1.3
        x*=v*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414;i=max(0,int(t*SR));e=min(s.n,i+n);s.d[i:e]+=x[:e-i];s.w[i:e]+=x[:e-i]*send
def hall(sec=2.4):
    n=int(SR*sec);t=np.arange(n)/SR;h=rng.standard_normal((n,2))*np.exp(-t*6.9/sec)[:,None];lo=sosfilt(butter(2,[180,3800],'band',fs=SR,output='sos'),h,axis=0);pre=int(.022*SR);y=np.zeros((n+pre,2));y[pre:]=lo*np.minimum(1,t/.03)[:,None]
    for k in range(10):
        j=int((.012+.07*rng.random())*SR);y[j,k%2]+=.6*(.8**k)*3
    return y/np.sqrt((y**2).sum()/2)
HALL=hall()
DEG=[0,2,4,5,7,9,11]
def deg(t):
    o=0
    while t[-1] in ',^':o+=-1 if t[-1]==',' else 1;t=t[:-1]
    return DEG[int(t)-1]+12*o
def chord(c):
    m=re.match(r'([A-G])(m?)(M7|7)?$',c);r=NN[m[1]];th=3 if m[2] else 4;q=[0,th,7]
    if m[3]:q.append(11 if m[3]=='M7' else 10)
    return r,q
def mel(s,met):
    o=[]
    for bi,b in enumerate(s.split('|')):
        T=b.split();assert len(T)==met,(b,len(T));i=0
        while i<met:
            if T[i] in '-.':i+=1;continue
            j=i+1
            while j<met and T[j]=='-':j+=1
            o.append((bi*met+i,j-i,deg(T[i])));i=j
    return o
def chords(s,met):
    o=[]
    for b in s.split():
        p=b.split('/');n=len(p)
        for k,c in enumerate(p):o.append((met//n,)+chord(c))
    return o
def clash(S):# 強い拍の長い音が和音とぶつかっていないか
    bad=[]
    for k in'AB':
        C=[];t=0
        for l,r,q in chords(S[k+'c'],S['met']):C.append((t,t+l,{(r+x)%12 for x in q},r));t+=l
        for a,l,m in mel(S[k],S['met']):
            if l<2:continue
            for x,y,pc,r in C:
                if x<=a<y and m%12 not in pc and any((m-p)%12 in(1,) for p in pc):bad.append((k,a//S['met']+1,a%S['met'],m%12,r))
    return bad
LV={'koto':1.0,'shakuhachi':.62,'flute':.40,'shamisen':.85,'french_horn':.62,'cello':.72,'celesta':.8,'music_box':.85,'vibraphone':.8,'acoustic_grand_piano':.7}
def render(S):
    met,e=S['met'],60/S['bpm']/2;barT=met*e;K=S['key'];tgt=100
    form=[('i',2 if barT>3.5 else 4)]+[(x,8) for x in ('ABA' if barT*28>78 else 'ABAcBA' if barT*28<58 else 'ABAcBA')]
    if sum(b for _,b in form)*barT>135:form=form[:4]+[('B',8),('A',8)] if barT<2.6 else form[:4]
    nb=sum(b if x!='c' else 4 for x,b in form);L=nb*barT;M=Mix(int((L+4.5)*SR));P=Mix(M.n);t0=0;ni=0;last=[60,64,67]
    hu=lambda s=.007:rng.normal(0,s);tot=len(form);seenA=0
    for si,(x,bars) in enumerate(form):
        if x=='c':bars=4
        src='B' if x=='B' else 'A';C=chords(S[src+'c'],met);
        if x in'ic':# 前奏とつなぎは、後半の和音だけで
            acc=0;need=bars*met;D=[]
            for c in reversed(C):
                if acc>=need:break
                D.insert(0,c);acc+=c[0]
            C=D
        if x=='A':seenA+=1
        full=x=='B' and si>2 or x=='A' and seenA>=2;fin=si==tot-1;dy={'i':.7,'c':.75}.get(x,1.0 if full else .86)
        t=t0
        for ci,(l,r,q) in enumerate(C):
            T=t;dur=l*e;rt=48+(r+K)%12;rt=rt if rt<=55 else rt-12
            pcs=[(r+K+z)%12 for z in q]
            # 和音の土台: 前の和音から近い並びを選ぶ
            best=None
            for a in range(52,64):
                if a%12 not in pcs:continue
                v=[a]
                while len(v)<3:
                    n=v[-1]+1
                    while n%12 not in pcs:n+=1
                    v.append(n)
                if len(q)==4 and len({n%12 for n in v}|{(r+K+q[3])%12})==3 and (r+K+q[3])%12 not in[n%12 for n in v]:v[-1]=v[-1]
                c=sum(abs(n-m) for n,m in zip(v,last))+abs(np.mean(v)-61)*.6
                if best is None or c<best[0]:best=(c,v)
            last=best[1]
            pv=.20*dy*(1.0 if S['pad']!='tremolo_strings' else .8)
            for i,m in enumerate(last):
                P.note(S['pad'],T+hu(.01),m,dur*.98,pv*(1.15 if i==2 else 1),(-.35,.0,.35)[i],.5,att=.35 if dur>1.5 else .12,rel=.55)
                if S.get('pad2') and (full or x=='B'):P.note(S['pad2'],T,m+(12 if i==0 else 0),dur*.98,.13*dy,(.3,0,-.3)[i],.6,att=.4,rel=.6)
            # 分散和音
            tones=[];b=rt+12;o=0
            while len(tones)<8:tones+= [b+12*o+z for z in q];o+=1
            pat=S['ap'].split();dens=1 if x!='i' else .9
            for i in range(l):
                p=pat[(i if l==met else i)%len(pat)]
                if p=='.':continue
                m=tones[int(p)];M.note(S['arp'],T+i*e+(S.get('sw',0)*e if i%2 else 0)+hu(.005),m,e*2.2,(.36 if i%4==0 else .27)*dy*dens*(1+hu(.06)),.38 if int(p)%2 else -.38 if S['lead']!='koto' else .3,.35,rel=.35)
            # 低音
            if x!='i' or ci>=len(C)//2:
                bp=S['bp'].split();i=0
                while i<l:
                    if bp[i]=='-':i+=1;continue
                    j=i+1
                    while j<l and bp[j]=='-':j+=1
                    m=rt-12+(7 if bp[i]=='5' else 0);m=m if m>=33 else m+12;M.note(S['bass'],T+i*e+hu(.004),m,(j-i)*e*.92,(.50 if i==0 else .36)*dy,0,.12,rel=.15);i=j
            t+=dur
        # 旋律
        if x in'AB':
            N=mel(S[x],met);ld=S['lead'] if x=='A' else S['lead2'];sec=S['lead2'] if x=='A' else S['lead']
            for a,l,m in N:
                T=t0+a*e+(S.get('sw',0)*e if a%2 else 0)+hu(.007);mm=m+K+60+(12 if True else 0);
                if ld in('cello','french_horn'):mm-=12
                if ld=='shakuhachi' and mm>84:mm-=12
                if ld=='shamisen':mm-=0 if mm<79 else 12
                acc_=1.12 if a%met==0 else 1.0 if a%(met//2)==0 else .9;phr=.92+.14*np.sin(np.pi*((a/met)%4)/4);v=.60*LV.get(ld,.7)*acc_*phr*dy
                br=ld in SUS;D=l*e*(.97 if br else 1)+(0 if br else .5);M.note(ld,T,mm,D,v,.06 if br else -.08,.42,slide=(45 if l>=2 and ld=='shakuhachi' and rng.random()<.6 else 0),vib=(11 if ld in('shakuhachi','flute','cello') and l>=3 else 0),att=.03 if br else 0,rel=.18 if br else .5)
                # 弦をはじく楽器は、長い音に飾りを入れる
                if ld in('koto','shamisen') and l>=4 and rng.random()<.45:M.note(ld,T-.075,mm+(2 if (m+2)%12 in(0,2,4,7,9) else 3 if (m+3)%12 in(0,2,4,7,9) else 12),.2,v*.42,-.08,.35,rel=.2)
                if full and l>=2 and a%(met//2)==0:# 重ねの旋律は、和音の中の近い下の音で
                    c=[z for z in range(mm-9,mm-2) if z%12 in _pc(S,x,a,met,K)]
                    if c:h=c[-1];s2=sec in SUS;M.note(sec,T+.012,h-(12 if sec in('french_horn','cello') else 0),l*e*(.95 if s2 else 1.1),v*.42*LV.get(sec,.7)/LV.get(ld,.7),-.35,.5,att=.08 if s2 else 0,rel=.3,vib=8 if s2 and l>=3 else 0)
        # 打楽器
        if S['perc'] and x!='i':
            for ins,(m,pt,v) in S['perc'].items():
                st=met*2;n=len(pt)
                for b in range(bars*(met*2)):
                    ch=pt[b%n]
                    if ch=='.':continue
                    if ins in('taiko_drum',) and x=='c' and b<bars*met:continue
                    if x=='A' and seenA==1 and si<2 and b%(met*4)>=met*2 and ins=='taiko_drum' and ch=='x':continue
                    g=v*(1 if ch=='X' else .55)*dy*(1+hu(.07));M.note(ins,t0+b*e/2+hu(.004),m+(5 if ch=='x' and ins=='taiko_drum' else 0),1.2,g,{'taiko_drum':0,'timpani':-.1,'woodblock':.45,'tinkle_bell':-.5}.get(ins,.4),.3,rel=.4)
        t0+=bars*barT
    dry=M.d+P.d;wet=M.w+P.w;y=dry+.55*np.stack([fftconvolve(wet[:,k],HALL[:,k])[:len(dry)] for k in(0,1)],1)
    y=sosfilt(butter(2,38,'high',fs=SR,output='sos'),y,axis=0);sh=sosfilt(butter(1,5200,'high',fs=SR,output='sos'),y,axis=0);y+=(.05 if S['lead']=='flute' else .18)*sh
    # 音量をそろえて、とがった所だけ丸める
    r=np.sqrt((y**2).mean());y*=.105/r;a=np.abs(y);th=.55;y=np.where(a>th,np.sign(y)*(th+(1-th)*.8*np.tanh((a-th)/((1-th)*.8))),y)
    f=int(.8*SR);y[-f:]*=np.linspace(1,0,f)[:,None];return y,L
def _pc(S,x,a,met,K):
    t=0
    for l,r,q in chords(S[x+'c'],met):
        if t<=a<t+l:return{(r+K+z)%12 for z in q}
        t+=l
    return set()
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    for s in S:
        if len(sys.argv)>1 and s['id'] not in sys.argv[1:]:continue
        print(s['id'],s['n'],'ぶつかり',clash(s))
        y,L=render(s);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','pipe:0','-c:a','libmp3lame','-b:a','96k','-ar','44100',f"out/{s['id']}.mp3"],input=y.astype('f4').tobytes(),check=True)
        json.dump(L,open(f"out/{s['id']}.len",'w'));print('  長さ %.1f秒 最大%.2f 音量%.3f %dKB'%(L,np.abs(y).max(),np.sqrt((y**2).mean()),os.path.getsize(f"out/{s['id']}.mp3")//1024),flush=True)
