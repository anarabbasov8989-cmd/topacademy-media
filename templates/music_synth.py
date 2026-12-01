import numpy as np
from scipy.signal import butter, sosfilt, lfilter, fftconvolve
from scipy.io import wavfile
SR=44100; BPM=100; beat=60/BPM; bar=4*beat; s16=beat/4
BARS=26; N=int(BARS*bar*SR)+SR*2
L=np.zeros(N); R=np.zeros(N); SC=np.ones(N)
rng=np.random.default_rng(3)
f=lambda m:440*2**((m-69)/12)
def lp(x,fc,o=2): return sosfilt(butter(o,fc,'low',fs=SR,output='sos'),x)
def hp(x,fc,o=2): return sosfilt(butter(o,fc,'high',fs=SR,output='sos'),x)
def add(sig,t,pan=0.0,g=1.0,buf=None):
    i=int(t*SR); j=min(N,i+len(sig)); s=sig[:j-i]*g
    if buf is not None: buf[i:j]+=s; return
    L[i:j]+=s*np.sqrt((1-pan)/2); R[i:j]+=s*np.sqrt((1+pan)/2)
CH=np.zeros((2,N))  # chord bus (sidechained)
def addc(sig,t,pan,g):
    i=int(t*SR); j=min(N,i+len(sig)); s=sig[:j-i]*g
    CH[0,i:j]+=s*np.sqrt((1-pan)/2); CH[1,i:j]+=s*np.sqrt((1+pan)/2)
def pluck(m,dur=0.6,damp=0.996,bright=3500):
    n=int(dur*SR); P=int(round(SR/f(m)))
    x=np.zeros(n); x[:P]=lp(rng.uniform(-1,1,P),bright)
    a=np.zeros(P+2); a[0]=1; a[P]=-0.5*damp; a[P+1]=-0.5*damp
    y=lfilter([1],a,x); return y*np.minimum(1,(dur-np.arange(n)/SR)/0.05).clip(0,1)
def epiano(m,dur=0.35):
    t=np.arange(int(dur*SR))/SR; fr=f(m)
    s=np.sin(2*np.pi*fr*t+0.6*np.sin(2*np.pi*fr*t)*np.exp(-t*12))
    return s*np.exp(-t*5)*np.minimum(1,t/0.003)*np.minimum(1,(dur-t)/0.04).clip(0,1)
def marimba(m):
    t=np.arange(int(0.6*SR))/SR; fr=f(m)
    return (np.sin(2*np.pi*fr*t)+0.25*np.sin(2*np.pi*4*fr*t)*np.exp(-t*25))*np.exp(-t*7)*np.minimum(1,t/0.002)
def kick():
    t=np.arange(int(0.4*SR))/SR; ph=2*np.pi*np.cumsum(48+110*np.exp(-t*35))/SR
    k=np.sin(ph)*np.exp(-t*7.5); k[:200]+=hp(rng.standard_normal(200),3000)*0.3*np.linspace(1,0,200)
    return np.tanh(k*1.5)
def snare():
    t=np.arange(int(0.22*SR))/SR
    n=lp(hp(rng.standard_normal(len(t)),1500),9000)*np.exp(-t*20)
    b=np.sin(2*np.pi*190*t)*np.exp(-t*30)
    return n*0.7+b*0.5
def hat(open_=False):
    d=0.25 if open_ else 0.05; t=np.arange(int(d*SR))/SR
    return lp(hp(rng.standard_normal(len(t)),8000,4),12000)*np.exp(-t*(12 if open_ else 70))
def sub(m,dur):
    t=np.arange(int(dur*SR))/SR; fr=f(m)
    s=np.tanh(1.6*(np.sin(2*np.pi*fr*t)+0.2*np.sin(2*np.pi*2*fr*t)))
    return lp(s*np.minimum(1,t/0.005)*np.minimum(1,(dur-t)/0.03).clip(0,1),300)
K,S=kick(),snare()
# vi IV I V in C : Am F C G
prog=[([57,60,64],33),([53,57,60],29),([55,60,64],36),([55,59,62],31)]
mel=[76,74,72,74, 72,69,67,69, 72,74,76,79, 76,74,72,None]  # 2 notes per bar-ish
kenv=np.exp(-np.arange(int(0.25*SR))/SR*14)
for b in range(BARS):
    t0=b*bar; tri,root=prog[b%4]
    intro=b<2; outro=b>=24; drums=2<=b<24; lead=(10<=b<18)
    # plucked guitar: syncopated strum 16th pattern
    for st in (0,3,6,8,11,14):
        for k,n in enumerate(tri):
            addc(pluck(n+12 if st in (6,14) else n,0.45),t0+st*s16+k*0.008,pan=0.4,g=0.16)
    # e-piano stabs on offbeats
    if not intro:
        for q in (0.5,1.5,2.5,3.5):
            for n in tri: addc(epiano(n),t0+q*beat,pan=-0.35,g=0.07)
    if drums:
        for q in (0,1.75,2.5) if b%2 else (0,2.5):
            add(K,t0+q*beat,0,0.62); i=int((t0+q*beat)*SR); j=min(N,i+len(kenv)); SC[i:j]=np.minimum(SC[i:j],1-0.55*kenv[:j-i])
        for q in (1,3): add(S,t0+q*beat,0,0.22)
        for e in range(16):
            sw=0.018 if e%2 else 0; v=[0.065,0.03,0.045,0.03][e%4]
            add(hat(e==14 and b%2==1),t0+e*s16+sw,0.3,v*(1.2 if e==14 and b%2 else 1))
        # bass pattern
        for q,d in ((0,0.7),(0.75,0.22),(1.5,0.4),(2.5,0.7),(3.5,0.4)):
            add(sub(root+12 if q==3.5 else root,d*beat*1.1),t0+q*beat,0,0.45)
    if intro or outro:
        for e in range(0,16,2): add(hat(),t0+e*s16,0.3,0.05)
    if lead:
        k=(b-10)%4
        for h in range(4):
            n=mel[k*4+h]
            if n: add(marimba(n),t0+h*beat+(0.25*beat if h%2 else 0),-0.15,0.17)
# filter intro chords
CH*=SC
CH[0]=lp(CH[0],6000); CH[1]=lp(CH[1],6000)
L+=CH[0]; R+=CH[1]
# short room reverb
tt=np.arange(int(0.7*SR))/SR
for idx in (0,1):
    ir=lp(rng.standard_normal(len(tt))*np.exp(-tt*7),5000); ir/=np.sqrt((ir**2).sum())*6
    x=L if idx==0 else R; wet=fftconvolve(x,ir)[:N]
    if idx==0: L=x+wet*0.5
    else: R=x+wet*0.5
mix=np.stack([L,R],1)
end=int(BARS*bar*SR)+SR; mix=mix[:end]
fi=int(0.05*SR); mix[:fi]*=np.linspace(0,1,fi)[:,None]
fo=int(3.5*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.3
mix=hp(mix.T,35).T
mix=np.tanh(mix/np.abs(mix).max()*1.4)/np.tanh(1.4)*0.9
wavfile.write("track2.wav",SR,(mix*32767).astype(np.int16)); print(len(mix)/SR)
