import wave,numpy as np,sys,json
def segs(f,gap=.33):
    w=wave.open(f);r=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;h=r//100;e=np.sqrt(np.array([np.mean(x[i:i+h]**2) for i in range(0,len(x)-h,h)])+1e-12);on=e>max(.012,e.max()*.05);S=[];i=0
    while i<len(on):
        if on[i]:
            j=i;q=0;k=i
            while k<len(on) and q<gap*100:
                if on[k]:j=k;q=0
                else:q+=1
                k+=1
            if j-i>8:S.append((i/100,(j+1)/100))
            i=k
        else:i+=1
    return x,r,S
if __name__=='__main__':
    for f in sys.argv[1:]:
        x,r,S=segs(f);print(f.split('/')[-1],round(len(x)/r,1),len(S),[(a,b,round(b-a,2)) for a,b in S])
