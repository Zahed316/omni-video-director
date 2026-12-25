from pathlib import Path
import subprocess
subs=[
("شروع روز",("رُزا، امروز از کجا شروع کنیم؟",2.85,5.48),("هر کاری داری، بسپار به من.",6.10,8.35)),
("تحلیل بازار",("کل بازار اختیار معامله رو بررسی کن.",2.00,5.10),("چشم، داده‌ها و ریسک‌ها رو بررسی می‌کنم.",5.20,8.30)),
("اتصال به گیت‌هاب و گوگل درایو",("به گیت‌هاب و گوگل درایوم وصلی؟",2.35,4.75),("بله، هر دو وصل هستن.",5.10,7.25)),
("کارگردانی و خلاقیت",("رُزا، یه ایده رو کارگردانی کنیم؟",2.15,5.15),("حتماً، ایده‌ات رو بگو.",5.48,7.60)),
("مدیریت سرور",("سرور آزمایشی حذف شد؟",2.10,4.10),("بله، حذف شد. دیگه هزینه‌ای کم نمی‌شه.",5.05,8.25)),
("همراهی در زندگی",("مرسی رُزا، امروز خیلی کمکم کردی.",1.40,5.20),("من همین‌جام، کنار تو.",5.48,7.98))
]
def ts(t):
    cs=round(t*100)
    h,cs=divmod(cs,360000); m,cs=divmod(cs,6000);s,cs=divmod(cs,100)
    return f'{h}:{m:02}:{s:02}.{cs:02}'
ass='''[Script Info]
ScriptType: v4.00+
PlayResX: 360
PlayResY: 640
WrapStyle: 0
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Noto Sans Arabic,21,&H00FFFFFF,&H00FFFFFF,&H70302724,&H00000000,1,0,0,0,100,100,0,0,3,7,0,8,22,22,47,1
Style: Dialogue,Noto Sans Arabic,28,&H00FFFFFF,&H00FFFFFF,&H00262424,&H90000000,1,0,0,0,100,100,0,0,1,2.2,0.8,2,20,20,78,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
for i,(title,first,second) in enumerate(subs):
    base=i*10
    ass+=f'Dialogue: 0,{ts(base+.10)},{ts(base+2.55)},Title,,0,0,0,,{title}\n'
    for text,st,end in (first,second):
        ass+=f'Dialogue: 1,{ts(base+st)},{ts(base+end)},Dialogue,,0,0,0,,{text}\n'
Path('A-Day-with-Rosa-Preview.fa.ass').write_text(ass,encoding='utf-8')
inputs=[Path('C01-Pilot-P02-Approved-Original-Audio-360p.mp4')]+[Path(f'C0{i}-Preview-360p.mp4') for i in range(2,7)]
cmd=['ffmpeg','-hide_banner','-y']
for f in inputs:cmd+=['-i',str(f)]
fg=[]
for i in range(6):
    fg += [f'[{i}:v]trim=duration=10,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{i}]',f'[{i}:a]atrim=duration=10,asetpts=PTS-STARTPTS,aresample=48000[a{i}]']
fg+=[''.join(f'[v{i}][a{i}]' for i in range(6))+'concat=n=6:v=1:a=1[v][a]',"[v]ass=A-Day-with-Rosa-Preview.fa.ass,fade=t=out:st=59.6:d=0.4[vout]"]
cmd+=['-filter_complex',';'.join(fg),'-map','[vout]','-map','[a]','-c:v','libx264','-preset','medium','-crf','20','-profile:v','high','-r','24','-c:a','aac','-b:a','160k','-movflags','+faststart','-t','60','A-Day-with-Rosa-60s-Preview-360p.mp4']
print('Render 6 clips / 60 seconds')
subprocess.run(cmd,check=True)
