"""Original, sample-free instrumental cue for A Day with Rosa — 60s."""
import math, wave
import numpy as np
from scipy import signal
from pathlib import Path
SR=48000; D=60.; N=int(SR*D)
rng=np.random.default_rng(62517); music=np.zeros((N,2),np.float32)
beat=.75 # 80 bpm; 20 bars, 4 beats each
def hz(n):return 440*2**((n-69)/12)
def note(at, midi, duration, amp, pan=0, voice='felt'):
    start=int(at*SR); n=min(int(duration*SR),N-start)
    if n<=0:return
    t=np.arange(n,dtype=np.float32)/SR; f=hz(midi); phi=rng.uniform(0,2*np.pi)
    if voice=='felt':
        env=(1-np.exp(-t/.008))*np.exp(-t/(.43+duration*.17))
        x=(np.sin(2*np.pi*f*t+phi)+.24*np.sin(2*np.pi*f*2.002*t+phi*.7)*np.exp(-t/0.30)+.11*np.sin(2*np.pi*f*3.007*t+phi*.3)*np.exp(-t/.12)+.035*np.sin(2*np.pi*f*4.02*t)*np.exp(-t/.06))
        x+=.04*rng.normal(0,1,n)*np.exp(-t/.019)
        x*=env
    elif voice=='pad':
        env=np.sin(np.pi*np.minimum(t/(duration*.26),1)/2)**2*np.sin(np.pi*np.minimum((duration-t)/(duration*.29),1)/2)**2
        x=(np.sin(2*np.pi*f*t+phi)+.37*np.sin(2*np.pi*f*1.004*t+phi*.8)+.18*np.sin(2*np.pi*f*1.997*t+phi*.3))
        x*=env*(.95+.05*np.sin(t*2*np.pi*.19+phi))
    elif voice=='bass':
        x=(np.sin(2*np.pi*f*t+phi)+.16*np.sin(2*np.pi*f*2*t))*np.minimum(t/.038,1)*np.exp(-t/.65)
    else:
        env=(1-np.exp(-t/.004))*np.exp(-t/.34)
        x=(np.sin(2*np.pi*f*t+phi)+.22*np.sin(2*np.pi*f*2.006*t+phi*.5)+.07*np.sin(2*np.pi*f*3.01*t))*env
    # taper every tail
    k=min(n,1440)
    x[-k:]*=np.linspace(1,0,k,dtype=np.float32)
    music[start:start+n,0]+=x*amp*np.sqrt((1-pan)*.5)
    music[start:start+n,1]+=x*amp*np.sqrt((1+pan)*.5)

# Each four-note voicing stays transparent; bass moves through common tones.
# D major / B minor, with sparse original melodic gestures.
bars=[
(38,[62,66,69,76]),(35,[59,66,69,74]),(43,[59,62,66,69]),(45,[57,61,64,71]),
(38,[62,66,69,73]),(42,[57,62,66,69]),(43,[59,62,66,74]),(45,[61,64,69,71]),
(35,[59,62,66,73]),(43,[59,62,66,69]),(38,[62,66,69,76]),(45,[57,61,64,71]),
(40,[59,64,67,74]),(43,[59,62,66,69]),(38,[62,66,69,73]),(45,[57,61,64,71]),
(35,[59,62,66,69]),(43,[59,62,66,74]),(45,[57,62,64,71]),(38,[62,66,69,76])]
mel={
0:[(1.0,76),(3.25,74)],2:[(.75,74),(2.75,78)],3:[(2.5,73)],
5:[(1.5,74)],7:[(.25,76),(2.75,73)],8:[(2.5,78)],10:[(.75,76),(2.5,81)],
12:[(1.5,74)],14:[(.5,76),(3.0,73)],16:[(1,74),(2.75,78)],18:[(.75,76),(2.75,73)],19:[(1.5,74)]}
for i,(root,voicing) in enumerate(bars):
    off=i*4*beat
    rise=.78 if i<3 else 1.0 if i<16 else .90
    for j,key in enumerate(voicing[:3]):
        note(off+.02,key-12,3.55,.026*rise,[-.65,.1,.65][j],'pad')
    note(off,root+12,1.8,.047*rise,-.04,'bass')
    if i<18:note(off+2*beat,root+12,1.2,.027*rise,.04,'bass')
    order=[0,2,1,3,2,1] if i%2==0 else [1,3,0,2,1,3]
    starts=[0,.75,1.5,2.25,3,3.5]
    for j,(step,ix) in enumerate(zip(starts,order)):
        if i>=18 and j in [3,5]: continue
        note(off+step*beat+rng.uniform(0,.015),voicing[ix],1.45,.037*rise*(1-.09*(j%3)),[-.32,.22,-.12,.33][j%4],'felt')
    for s,k in mel.get(i,[]):
        note(off+s*beat,k,1.55,.025*rise,.30 if i%2 else -.23,'bell')
# Layer very short filtered early reflections for depth; no sampled sounds.
dry=music.copy()
for delay,g,cross in [(0.063,.11,True),(.137,.08,False),(.241,.055,True),(.389,.033,False)]:
    k=int(delay*SR); src=dry[:-k,::-1] if cross else dry[:-k]
    music[k:]+=src*g
# Remove extremely low content; soften the upper spectrum.
sos=signal.butter(2,[70,4200],btype='bandpass',fs=SR,output='sos')
music=signal.sosfilt(sos,music,axis=0).astype(np.float32)
env=np.ones(N,np.float32);f1=int(SR*1.1);f2=int(SR*2.0)
env[:f1]=np.sin(np.linspace(0,np.pi/2,f1,dtype=np.float32))**2
env[-f2:]=np.cos(np.linspace(0,np.pi/2,f2,dtype=np.float32))**2
music*=env[:,None]
# Set score stem RMS to -25 dBFS; mixing stage ducks and trims underneath speech.
rms=np.sqrt(np.mean(music**2));music*=10**(-25/20)/max(rms,1e-8)
peak=float(np.max(np.abs(music))); print(f'original score: rms {20*np.log10(np.sqrt(np.mean(music**2))):.2f} dBFS, peak {20*np.log10(peak):.2f} dBFS')
out=(np.clip(music,-.99,.99)*32767).astype('<i2')
with wave.open('Rosa-Original-Instrumental-60s.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(out.tobytes())
