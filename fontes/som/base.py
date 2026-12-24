import sys,types,subprocess
sys.modules['pyaudio']=types.ModuleType('pyaudio')
import numpy as np,tinysoundfont as T
from scipy.signal import fftconvolve,butter,sosfilt
SR=44100;SF='/home/claude/som/node_modules/generaluser/GeneralUser.sf2'
def stem(ev,prog,bank=0,dur=60,drum=False,cc=(),vib=()):
    """ev: (inicio, nota, duração, força) em segundos; cc: (tempo, valor) de expressão"""
    s=T.Synth(samplerate=SR,gain=-6);i=s.sfload(SF);s.program_select(0,i,128 if drum else bank,prog,drum) if drum else s.program_select(0,i,bank,prog)
    q=[(a,1,n,v) for a,n,d,v in ev]+[(a+d,0,n,0) for a,n,d,v in ev]+[(t,2,0,v) for t,v in cc]+[(t,3,0,v) for t,v in vib];q.sort(key=lambda e:(e[0],e[1]));out=[];pos=0;N=int(dur*SR)
    def g(n):
        nonlocal pos
        if n>0:out.append(np.frombuffer(bytes(s.generate(n)),np.float32).reshape(-1,2).copy());pos+=n
    for t,k,n,v in q:
        g(min(N,int(max(0,t)*SR))-pos)
        if k==1:s.noteon(0,int(n),int(np.clip(v,1,127)))
        elif k==0:s.noteoff(0,int(n))
        elif k==3:s.pitchbend(0,int(np.clip(8192+v,0,16383)))
        else:s.control_change(0,11,int(np.clip(v,0,127)))
    g(N-pos);return np.concatenate(out)[:N]
def filt(x,lo=None,hi=None):
    if lo:x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi:x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x,axis=0)
    return x
def pan(x,p):a=(p+1)*np.pi/4;m=x.mean(1,keepdims=True);w=.45;return np.hstack([(m[:,0]*(1-w)+x[:,0]*w)[:,None]*np.cos(a)*1.41,(m[:,0]*(1-w)+x[:,1]*w)[:,None]*np.sin(a)*1.41])
def sala(seg=3.2,seed=1,escuro=3800):
    r=np.random.default_rng(seed);n=int(seg*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for lo,hi,k in((120,600,1.),(600,2000,.8),(2000,escuro,.45)):
        z=r.normal(0,1,(n,2));z=filt(z,lo,hi);o+=z*np.exp(-6.9*t/(seg*k))[:,None]
    pre=int(.022*SR);o[:int(.012*SR)]*=np.linspace(0,1,int(.012*SR))[:,None];o=np.vstack([np.zeros((pre,2)),o])
    for d,g in((.013,.5),(.021,.4),(.034,.32),(.047,.24)):o[int(d*SR)]+=g*8
    return o/np.sqrt((o**2).sum(0))
def nivel(a,db):# volume medido só onde o instrumento toca
    f=2048;m=a.mean(1);n=len(m)//f;e=np.sqrt((m[:n*f].reshape(n,f)**2).mean(1));k=e>e.max()*.06;return 10**(db/20)/np.sqrt((e[k]**2).mean())
def mix(parts,loop,ir,out,alvo=-19):
    """parts: (áudio, volume, pan, reverb). A cauda volta para o começo, sem emenda."""
    n=int(round(loop*SR));N=max(len(p[0]) for p in parts)
    dry=np.zeros((N,2));wet=np.zeros((N,2))
    for a,v,p,r in parts:
        a=pan(a*nivel(a,v),p);dry[:len(a)]+=a;wet[:len(a)]+=a*r
    w=np.stack([fftconvolve(wet[:,c],ir[:,c]) for c in(0,1)],1);tot=np.zeros((len(w),2));tot[:N]+=dry;tot+=w
    L=np.zeros((n,2))
    for k in range(0,len(tot),n):s=tot[k:k+n];L[:len(s)]+=s
    L=filt(np.vstack([L,L]),28)[n:]
    rms=np.sqrt((L**2).mean());L*=10**(alvo/20)/rms;L=np.tanh(L*1.05)/1.05;pk=np.abs(L).max();print(out,'dur',round(loop,1),'pico',round(pk,2),'emenda',round(float(np.abs(L[0]-L[-1]).max()),4))
    pc=(np.clip(L,-1,1)*32767).astype(np.int16);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le',out+'.wav'],input=pc.tobytes(),check=True);return L
R=np.random.default_rng(7)
hz=lambda ev,t=.012,v=6:[(max(0,a+R.normal(0,t)),n,d,x+R.normal(0,v)) for a,n,d,x in ev]
def arco(ev,lo=58,hi=118):# cada nota longa cresce e morre
    c=[]
    for a,n,d,v in ev:
        for k in np.linspace(0,1,9):c.append((a+k*d*.97,lo+(hi-lo)*np.sin(np.pi*min(1,k*1.05))**.7*(.75+.25*min(1,d/2))))
    return c

def vibrato(ev,hz=5.4,cents=26,porta=0):# entra depois do ataque, como numa voz
    o=[]
    for a,n,d,v in ev:
        for t in np.arange(0,d,.014):o.append((a+t,8192*cents/200*np.sin(2*np.pi*hz*t)*np.clip((t-.28)/.6,0,1)*(.8+.2*np.sin(a))))
    return o
