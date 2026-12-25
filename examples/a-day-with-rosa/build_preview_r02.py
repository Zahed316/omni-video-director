"""R02: targeted Flow audio patches, preserve source visuals, pace and original score."""
import math, subprocess, wave
from pathlib import Path
import numpy as np
from scipy import signal
SR=48000; FPS=24; SPF=SR//FPS
files=[Path('C01-Pilot-P02-Approved-Original-Audio-360p.mp4')]+[Path(f'C0{i}-Preview-360p.mp4') for i in range(2,7)]
# Deliberate trims, exact frame boundaries. Short dissolves only when moving between locations.
cuts=[(6,236),(4,240),(8,237),(5,235),(0,240),(0,240)]
overlaps=[0,5,0,0,6]
lengths=[e-s for s,e in cuts]
starts=[0]
for k in range(1,len(cuts)):
    starts.append(starts[-1]+lengths[k-1]-overlaps[k-1])
total=(starts[-1]+lengths[-1]); runtime=total/FPS; samples=total*SPF
print('Frame starts:',starts,'runtime',runtime)
def read_audio(f):
    b=subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-ac','2','-ar',str(SR),'-f','f32le','-'])
    return np.frombuffer(b,dtype=np.float32).reshape(-1,2).copy()
def patch(old,edit,t0,t1):
    # align based on broadband waveform (dominant exact-source shift).
    x=old.mean(axis=1); y=edit.mean(axis=1)
    # Downsample for correlation, then refine integer shift at original rate.
    xx=x[::3];yy=y[::3];corr=signal.correlate(yy,xx,method='fft')
    lags=signal.correlation_lags(len(yy),len(xx));mask=np.abs(lags)<1600
    k=int(lags[mask][np.argmax(corr[mask])])*3
    lag=max(range(k-6,k+7),key=lambda l:float(np.dot(x[10000:390000],y[10000+l:390000+l])))
    print('native audio alignment lag:',lag/SR,'sec')
    a=int(t0*SR); b=int(t1*SR); ramp=int(.09*SR)
    w=np.ones(b-a,np.float32)
    w[:ramp]=np.sin(np.linspace(0,np.pi/2,ramp))**2
    w[-ramp:]=np.cos(np.linspace(0,np.pi/2,ramp))**2
    old[a:b]=old[a:b]*(1-w[:,None])+edit[a+lag:b+lag]*w[:,None]
    return old
sources=[read_audio(f) for f in files]
# C02 female reply only: preserve the male voice/audio. C03 male question only: preserve the female reply.
sources[1]=patch(sources[1],read_audio('C02-Pronunciation-Edit-360p.mp4'),5.06,8.85)
sources[2]=patch(sources[2],read_audio('C03-Pronunciation-Edit-360p.mp4'),2.21,4.92)
# Level-match modestly, preserving original voices and scene ambience. Limit changes to +/- 1.2 dB.
segments=[]
for i,(a,(s,e)) in enumerate(zip(sources,cuts)):
    x=a[s*SPF:e*SPF].copy()
    level=20*np.log10(max(1e-8,np.sqrt(np.mean(x*x))))
    gain=np.clip(-18.7-level,-1.2,1.2)
    x*=10**(gain/20)
    print(f'C0{i+1} scene RMS {level:.1f}, gain {gain:+.1f} dB')
    segments.append(x)
dialog=segments[0]
for k in range(1,6):
    x=segments[k]; ov=overlaps[k-1]*SPF
    if ov:
        w=np.linspace(0,1,ov,dtype=np.float32)
        blend=dialog[-ov:]*(1-w[:,None])+x[:ov]*w[:,None]
        dialog=np.concatenate([dialog[:-ov],blend,x[ov:]],axis=0)
    else:
        # brief low-level ambience fades at hard picture cuts; retain all spoken lines.
        f=int(.055*SR)
        dialog[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None]**2
        x[:f]*=np.sin(np.linspace(0,np.pi/2,f))[:,None]**2
        dialog=np.concatenate([dialog,x],axis=0)
assert len(dialog)==samples
# Re-time the original, sample-free score to fit the revised edit, pitch preserved.
rate=60/runtime
b=subprocess.check_output(['ffmpeg','-v','error','-i','Rosa-Original-Instrumental-60s.wav','-af',f'atempo={rate:.10f},apad','-t',f'{runtime:.9f}','-ac','2','-ar',str(SR),'-f','f32le','-'])
score=np.frombuffer(b,dtype=np.float32).reshape(-1,2).copy()
score=np.pad(score,((0,max(0,samples-len(score))),(0,0)))[:samples]
# Speech-sensitive music ducking, moderate level, slow release to avoid pumping.
mono=dialog.mean(axis=1); hop=960
padded=np.pad(mono,(0,(-len(mono))%hop))
rms=np.sqrt(np.mean(padded.reshape(-1,hop)**2,axis=1))
threshold=10**(-32/20)
activity=np.clip((20*np.log10(np.maximum(rms,1e-7))-(-36))/17,0,1)
# Smooth attack (100ms) and release (440ms); mini lookahead prevents masking the start.
ahead=np.maximum.reduce([np.roll(activity,-j) for j in range(4)])
ahead[-3:]=activity[-3:]
state=0; env=[]
for target in ahead:
    alpha=1-math.exp(-.02/(.10 if target>state else .44));state+=(target-state)*alpha; env.append(state)
ducks=np.interp(np.arange(samples),np.arange(len(env))*hop+hop/2,env,left=env[0],right=env[-1])
musicgain=10**((-3.5-6.5*ducks)/20)
music=score*musicgain[:,None]
# graceful ending and tiny headroom; original dialog remains the focal layer.
f=int(.65*SR);music[-f:]*=np.linspace(1,0,f,dtype=np.float32)[:,None]
mix=dialog+music
peak=np.max(np.abs(mix)); gain=min(1.,10**(-1/20)/peak)
mix*=gain
print('dialog rms %.1f, music rms %.1f, total peak %.1f dBFS' %(20*np.log10(np.sqrt(np.mean(dialog**2))),20*np.log10(np.sqrt(np.mean(music**2))),20*np.log10(np.max(np.abs(mix)))))
def wav(name,x):
    with wave.open(name,'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-.999,.999)*32767).astype('<i2').tobytes())
wav('Rosa-R02-Mix.wav',mix)
# Caption timings shifted by actual cut starts; approximate speech windows remain director-reviewable.
subs=[
("شروع روز",("رُزا، امروز از کجا شروع کنیم؟",2.85,5.48),("هر کاری داری، بسپار به من.",6.10,8.35)),
("تحلیل بازار",("کل بازار اختیار معامله رو بررسی کن.",2.00,5.10),("چَشم، داده‌ها و ریسک‌ها رو بررسی می‌کنم.",5.20,8.30)),
("اتصال به گیت‌هاب و گوگل درایو",("به گیت‌هاب و گوگل درایوم وصلی؟",2.35,4.75),("بله، هر دو وصل هستن.",5.10,7.25)),
("کارگردانی و خلاقیت",("رُزا، یه ایده رو کارگردانی کنیم؟",2.15,5.15),("حتماً، ایده‌ات رو بگو.",5.48,7.60)),
("مدیریت سرور",("سرور آزمایشی حذف شد؟",2.10,4.10),("بله، حذف شد. دیگه هزینه‌ای کم نمی‌شه.",5.05,8.25)),
("همراهی در زندگی",("مرسی رُزا، امروز خیلی کمکم کردی.",1.40,5.20),("من همین‌جام، کنار تو.",5.48,7.98))]
def ts(t):
    cs=round(t*100); h,cs=divmod(cs,360000); m,cs=divmod(cs,6000);s,cs=divmod(cs,100)
    return f'{h}:{m:02}:{s:02}.{cs:02}'
ass=Path('A-Day-with-Rosa-Preview.fa.ass').read_text(encoding='utf-8').split('[Events]')[0]+'[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
for i,(title,first,second) in enumerate(subs):
    base=starts[i]/FPS; trim=cuts[i][0]/FPS
    ass+=f'Dialogue: 0,{ts(base+.28)},{ts(base+2.35)},Title,,0,0,0,,{{\\fad(130,180)}}{title}\n'
    for text,st,end in (first,second):
        ass+=f'Dialogue: 1,{ts(base+st-trim)},{ts(base+end-trim)},Dialogue,,0,0,0,,{text}\n'
Path('A-Day-with-Rosa-R02.fa.ass').write_text(ass,encoding='utf-8')
# Source visuals remain the approved draft, no generative re-render used for imagery.
cmd=['ffmpeg','-hide_banner','-y']
for f in files:cmd+=['-i',str(f)]
cmd+=['-i','Rosa-R02-Mix.wav']
fg=[]
for i,(s,e) in enumerate(cuts):
    fg.append(f'[{i}:v]trim=start_frame={s}:end_frame={e},setpts=PTS-STARTPTS,fps=24,setsar=1,format=yuv444p,settb=1/24[v{i}]')
fg+=['[v0][v1]concat=n=2:v=1:a=0,fps=24,settb=1/24[g1]','[v2][v3][v4]concat=n=3:v=1:a=0,fps=24,settb=1/24[g2]',
     f'[g1][g2]xfade=transition=fade:duration={overlaps[1]/FPS:.9f}:offset={starts[2]/FPS:.9f}[h1]',
     f'[h1][v5]xfade=transition=fade:duration={overlaps[4]/FPS:.9f}:offset={starts[5]/FPS:.9f}[h2]',
     f'[h2]trim=end_frame={total},setpts=PTS-STARTPTS,ass=A-Day-with-Rosa-R02.fa.ass,fade=t=out:st={runtime-.43:.9f}:d=0.43,format=yuv420p[vout]']
cmd+=['-filter_complex_threads','1','-filter_complex',';'.join(fg),'-map','[vout]','-map','6:a:0','-c:v','libx264','-preset','medium','-crf','20','-profile:v','high','-r','24','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',f'{runtime:.9f}','A-Day-with-Rosa-R02-360p.mp4']
subprocess.run(cmd,check=True)
