"""Code-rendered vertical behind-the-scenes film using real A Day with Rosa media."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import subprocess, numpy as np, math
from functools import lru_cache

W,H,FPS=720,1280,24
DURS=[4,4.5,5.5,4.5,5,5.5,6.5,6.5,4.5]
TOTAL=round(sum(DURS)*FPS)
ROOT=Path('.')
REG='/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf'
BOLD='/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'
LAT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
INK=(16,18,31); PAPER=(247,247,252); MUTE=(179,183,204); LILAC=(192,169,255); AQUA=(112,229,210); PINK=(242,151,195)
@lru_cache(None)
def font(size,bold=False,latin=False):
    return ImageFont.truetype(LAT if latin else BOLD if bold else REG,size)
def ease(x):
    x=max(0,min(1,x));return x*x*(3-2*x)
def txt(d,text,x,y,size=34,fill=PAPER,bold=False,align='right',latin=False):
    f=font(size,bold,latin)
    args={} if latin else {'direction':'rtl','language':'fa'}
    box=d.textbbox((0,0),text,font=f,**args);w=box[2]-box[0];xx=x-w if align=='right' else x-w/2 if align=='center' else x
    d.text((round(xx-box[0]),round(y-box[1])),text,font=f,fill=fill,**args)
def rect(d,box,fill,r=22,outline=None,width=1):
    d.rounded_rectangle(tuple(map(int,box)),radius=r,fill=fill,outline=outline,width=width)
@lru_cache(None)
def mask(w,h,r):
    m=Image.new('L',(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=r,fill=255);return m
@lru_cache(None)
def still(path,w,h,contain=False):
    im=Image.open(ROOT/path).convert('RGB')
    if contain:
        im=ImageOps.contain(im,(w,h),Image.Resampling.LANCZOS)
        base=Image.new('RGB',(w,h),(26,27,42));base.paste(im,((w-im.width)//2,(h-im.height)//2));return base
    return ImageOps.fit(im,(w,h),Image.Resampling.LANCZOS)
def vid(path,start,duration,w=320,h=568):
    cmd=['ffmpeg','-v','error','-ss',str(start),'-i',str(ROOT/path),'-t',str(duration),'-an','-vf',f'fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-']
    b=subprocess.check_output(cmd);n=len(b)//(w*h*3)
    if n==0:raise ValueError(path)
    return np.frombuffer(b[:n*w*h*3],np.uint8).reshape(n,h,w,3)
# Actual source clips; downsample only for the graphic panels.
V={
'hero':vid('A-Day-with-Rosa-Final-720p.mp4',.5,3.8,320,568),
'finale':vid('A-Day-with-Rosa-Final-720p.mp4',52.8,4.6,320,568),
'turn':vid('Rosa-T02-turnaround-360p.mp4',.5,5.1,200,356),
'rosa_voice':vid('Rosa-T04-Persian-Playful-360p.mp4',.5,4.5,240,426),
'man_voice':vid('Protagonist-T07-Natural-Mid-Low-Persian-360p.mp4',0,3.9,240,426),
'flow2':vid('C02-Preview-360p.mp4',3,4.8,320,568),
'flow6':vid('C06-Preview-360p.mp4',4.5,5,320,568),
'p01':vid('C01-Pilot-P01-Morning-360p.mp4',1.8,4.5,260,462),
'p02':vid('C01-Pilot-P02-Approved-Original-Audio-360p.mp4',1.8,4.5,260,462),
'adr2':vid('C02-ADR-Alternate-360p.mp4',.5,4,228,405),
'adr3':vid('C03-ADR-Alternate-360p.mp4',.5,4,228,405),
'final3':vid('A-Day-with-Rosa-Final-720p.mp4',20.5,4.8,320,568),
}
# Actual envelope from the independent C03 speech recording; never show its frontal audition image.
raw=subprocess.check_output(['ffmpeg','-v','error','-i','C03-ADR-Alternate-360p.mp4','-ac','1','-ar','8000','-f','f32le','-'])
adr_pcm=np.frombuffer(raw,np.float32);bins=72
adr_env=np.array([np.sqrt(np.mean(a*a)) for a in np.array_split(adr_pcm,bins)])
adr_env=np.minimum(1,adr_env/max(1e-8,np.percentile(adr_env,94)))
# Low-cost procedural graphic background, static gradient with large soft glows.
yy,xx=np.mgrid[0:H,0:W];bg=np.zeros((H,W,3),np.float32)
for i,c in enumerate(INK):bg[:,:,i]=c
for cx,cy,s,color in [(630,180,405,(52,32,89)),(55,1000,430,(14,63,68)),(520,1150,400,(28,20,48))]:
    g=np.exp(-((xx-cx)**2+(yy-cy)**2)/(2*s*s))
    for k in range(3):bg[:,:,k]+=g*color[k]*.62
bg=Image.fromarray(np.uint8(np.clip(bg,0,255)))
def card(canvas,asset,x,y,w,h,t=0,contain=False,border=LILAC,r=26):
    x,y,w,h=map(round,(x,y,w,h));d=ImageDraw.Draw(canvas)
    rect(d,(x-3,y-3,x+w+3,y+h+3),border,r+3)
    if asset in V:
        frame=V[asset][min(len(V[asset])-1,max(0,int(t*FPS)))]
        im=ImageOps.fit(Image.fromarray(frame),(w,h),Image.Resampling.BICUBIC)
    else:im=still(asset,w,h,contain)
    canvas.paste(im,(x,y),mask(w,h,r))
def label(d,text,x,y,w=None,color=LILAC,latin=False):
    f=font(22,True,latin);a={} if latin else {'direction':'rtl','language':'fa'};b=d.textbbox((0,0),text,font=f,**a)
    width=w or (b[2]-b[0]+34)
    rect(d,(x-width/2,y,x+width/2,y+39),(45,43,65),16,outline=(75,68,100))
    txt(d,text,x,y+7,22,color,True,'center',latin)
def line(d,lines,y,sz=31,fill=MUTE,gap=47,x=655):
    for i,l in enumerate(lines):txt(d,l,x,y+i*gap,sz,fill,False)
def head(canvas,idx,title,sub,t):
    d=ImageDraw.Draw(canvas);tween=1-ease(t/.48)
    txt(d,'ROSA  /  DOT',48,60,21,LILAC,True,'left',True)
    txt(d,'پشت صحنه',672,57,22,MUTE,True)
    # top thin rule with lilac signal
    d.line((48,103,672,103),fill=(83,75,119),width=2)
    shift=round(34*tween)
    if idx:txt(d,f'مرحلهٔ {str(idx).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))} از ۷' if idx<=7 else 'خروجی پروژه',672,130+shift,23,AQUA,True)
    txt(d,title,672,174+shift,47,PAPER,True)
    txt(d,sub,672,246+shift,26,MUTE)
    return d
def footer(d,idx,t,globalt):
    d.line((48,1177,672,1177),fill=(67,65,88),width=2)
    barx=48
    for j in range(len(DURS)):
        ww=60 if j==idx else 52
        color=LILAC if j==idx else (111,105,143) if j<idx else (49,48,70)
        rect(d,(barx,1201,barx+ww,1208),color,4)
        barx+=68
    txt(d,'از ایده تا ساخت، با تصمیم‌های کارگردان',672,1222,21,MUTE)
def panel(d,x,y,w,h,label_text,value,accent=LILAC):
    rect(d,(x,y,x+w,y+h),(33,33,51),24,outline=(73,68,96))
    txt(d,label_text,x+w-20,y+18,24,MUTE)
    txt(d,value,x+w-20,y+60,36,accent,True)
def draw_scene(idx,t,globalt):
    c=bg.copy();d=ImageDraw.Draw(c)
    # restrained animated dot pulse at header, not behind private UI
    rad=7+int(2*math.sin(globalt*3));d.ellipse((48-rad,35-rad,48+rad,35+rad),fill=AQUA)
    if idx==0:
        head(c,idx,'از یک ایده تا یک فیلم','یک روز با رُزا، پشت صحنهٔ ساخت',t)
        a=ease(t/.55);card(c,'hero',55-int(40*(1-a)),340,318,565,t,False,LILAC,30)
        card(c,'finale',351+int(40*(1-a)),410,314,510,t,False,AQUA,30)
        d=ImageDraw.Draw(c)
        label(d,'نماهای واقعی فیلم',360,936,260)
        txt(d,'کارگردانی: زاهد',672,1030,36,PAPER,True)
        txt(d,'اجرای مراحل با دستیار دات، رُزا',672,1084,30,LILAC)
    elif idx==1:
        head(c,idx,'ایده و تصمیم‌گیری','خلاصهٔ انتخاب‌های واقعی کارگردان',t)
        items=[('هدف','یک روز با رُزا'),('قالب','عمودی ۹:۱۶'),('مدت اولیه','۶۰ ثانیه'),('زبان','فارسی')]
        for j,(k,v) in enumerate(items):
            a=ease((t-j*.14)/.55);x=52+(j%2)*318;y=321+(j//2)*180+int(32*(1-a))
            panel(d,x,y,298,148,k,v,AQUA if j==2 else LILAC)
        rect(d,(52,720,668,1014),(27,28,44),28,outline=(84,74,116))
        txt(d,'OVD',80,752,32,LILAC,True,'left',True)
        txt(d,'۱۱ معیار کارگردانی',640,748,37,PAPER,True)
        line(d,['شخصیت، صحنه، حرکت و دوربین','نور، زمان‌بندی، صدا و پیوستگی'],826,29,MUTE,54,640)
        label(d,'پرسش و پاسخ، نه تصمیم خودسرانه',360,1047,520,AQUA)
    elif idx==2:
        head(c,idx,'طراحی شخصیت','از شکل اولیه تا مرجع‌های تاییدشده',t)
        items=[('Rosa-v4-front-neutral.jpg','نمای روبه‌رو','V4'),('Rosa-v7-soft-rear-three-quarter.jpg','نمای سه‌رخ','V7'),('Rosa-v9-vivid-praise-blush.jpg','حالت تعریف','V9')]
        for j,(asset,name,v) in enumerate(items):
            a=ease((t-j*.14)/.55);x=49+j*211;y=324+int(24*(1-a))
            card(c,asset,x,y,195,195,t,False,LILAC if j!=2 else PINK,20)
            d=ImageDraw.Draw(c);txt(d,name,x+195/2,y+215,23,PAPER,True,'center');txt(d,v,x+195/2,y+252,19,MUTE,True,'center',True)
        card(c,'Protagonist-v5-Chabahar-Garment-Reference.jpg',53,645,204,348,t,False,AQUA,24)
        card(c,'turn',279,645,182,323,t,False,LILAC,24)
        d=ImageDraw.Draw(c);txt(d,'لباس بلوچی',154,1013,23,PAPER,True,'center');txt(d,'تست چرخش',370,990,23,PAPER,True,'center')
        txt(d,'رُزا',656,697,45,LILAC,True);txt(d,'چهرهٔ',656,765,28,MUTE);txt(d,'ثابت و',656,809,28,MUTE);txt(d,'خوانا',656,853,28,MUTE)
        txt(d,'مرجع‌های واقعی ساخته‌شده در فلو',672,1101,27,MUTE)
    elif idx==3:
        head(c,idx,'ساخت دنیا و محیط','سه لوکیشن و وسایل ثابت',t)
        places=[('Home-Desk-v1-Balochi-Accent.jpg','خانه'),('Cafe-Desk-v1-Courtyard-Palm.jpg','کافه'),('Lipar-Waterfront-v1-Blue-Hour.jpg','چابهار')]
        for j,(path,labeltext) in enumerate(places):
            y=337+int(30*(1-ease((t-j*.18)/.55)));x=49+j*211
            card(c,path,x,y,195,347,t,False,(LILAC,AQUA,PINK)[j],22)
            d=ImageDraw.Draw(c);txt(d,labeltext,x+97,y+366,26,PAPER,True,'center')
        rect(d,(52,795,668,1050),(31,31,49),24,outline=(75,68,100))
        card(c,'Phone-v1-Extracted-from-Home.png',68,812,156,214,t,True,LILAC,17)
        card(c,'Laptop-v1-Extracted-from-Home.png',242,812,207,214,t,True,AQUA,17)
        d=ImageDraw.Draw(c);txt(d,'ثبات اشیا',645,845,32,PAPER,True);line(d,['گوشی','لپ‌تاپ','در همهٔ نماها'],907,23,MUTE,37,645)
    elif idx==4:
        head(c,idx,'استوری‌بورد و صدا','۲۴ قاب طراحی و دو صدای فارسی',t)
        card(c,'C01-Storyboard-v2.jpg',52,322,290,515,t,False,LILAC,24)
        card(c,'rosa_voice',374,322,294,256,t,False,AQUA,21)
        card(c,'man_voice',374,614,294,223,t,False,PINK,21)
        d=ImageDraw.Draw(c);label(d,'استوری‌بورد واقعی',197,858,278);label(d,'تست صدای رُزا',521,583,275,AQUA);label(d,'تست صدای مرد',521,858,275,PINK)
        rect(d,(52,937,668,1089),(31,31,49),24)
        txt(d,'Voice Lab',74,960,27,LILAC,True,'left',True);txt(d,'صدای زنانه و مردانهٔ طبیعی',646,955,29,PAPER,True)
        line(d,['تست کم‌هزینه و بازبینی تلفظ فارسی'],1020,27,MUTE,45,646)
    elif idx==5:
        head(c,idx,'کنترل خودکار گوگل فلو','ارسال پرومپت‌ها و مرجع‌ها توسط رُزا',t)
        rect(d,(52,315,668,438),(35,37,54),24,outline=(91,80,127))
        txt(d,'OMNI 1.2 FLASH',74,336,27,PAPER,True,'left',True)
        for j,(v,col) in enumerate([('360P',AQUA),('9:16',LILAC),('10S',PINK),('×1',PAPER)]):
            txt(d,v,115+j*152,390,27,col,True,'center',True)
        card(c,'flow2',52,474,294,522,t,False,LILAC,25)
        card(c,'flow6',374,474,294,522,t,False,AQUA,25)
        d=ImageDraw.Draw(c);label(d,'پیش‌نمایش بازار',199,1015,285);label(d,'پیش‌نمایش ساحل',521,1015,285,AQUA)
        txt(d,'۶ کلیپ، ابتدا با کیفیت و هزینهٔ پایین',672,1100,28,MUTE,True)
    elif idx==6:
        head(c,idx,'آزمون و اصلاح','بازبینی واقعی؛ هر آزمون موفق نیست',t)
        if t<3.35:
            card(c,'p01',55,333,290,515,t,False,PINK,25)
            card(c,'p02',375,333,290,515,t,False,AQUA,25)
            d=ImageDraw.Draw(c);label(d,'قبل: حلقهٔ اضافی',200,871,286,PINK);label(d,'بعد: حذف حلقه',520,871,286,AQUA)
            txt(d,'اصلاح حلقه موفق بود',672,975,34,PAPER,True);txt(d,'کوچک‌کردن اندازه هنوز کامل نشده بود',672,1035,26,MUTE)
        else:
            u=t-3.35
            card(c,'adr2',55,333,290,515,u,False,LILAC,25)
            d=ImageDraw.Draw(c);rect(d,(372,330,668,851),(42,45,65),27,outline=AQUA,width=3)
            txt(d,'C03 ADR',520,383,30,AQUA,True,'center',True)
            txt(d,'صدای ضبط‌شده',520,451,29,PAPER,True,'center')
            txt(d,'بدون نمایش چهره',520,505,24,MUTE,False,'center')
            progress=min(1.,u/3.15)
            for k,val in enumerate(adr_env):
                x=396+k*3.4;h=8+val*178
                d.line((x,628-h/2,x,628+h/2),fill=(AQUA if k/bins<=progress else (99,114,141)),width=2)
            txt(d,'۶ ثانیه',520,766,27,MUTE,True,'center')
            d=ImageDraw.Draw(c);label(d,'ضبط دوبارهٔ رُزا',200,871,286);label(d,'ضبط دوبارهٔ مرد',520,871,286,AQUA)
            txt(d,'اصلاح تلفظ مستقیم جواب نداد',672,975,33,PAPER,True)
            txt(d,'بازنویسی دو جمله و دوبلهٔ جداگانه',672,1033,28,MUTE)
    elif idx==7:
        head(c,idx,'تدوین با کد','حفظ تصویر و اصلاح صدا و زیرنویس',t)
        card(c,'final3',52,321,294,522,t,False,LILAC,25)
        card(c,'finale',374,321,294,522,t,False,AQUA,25)
        d=ImageDraw.Draw(c);label(d,'نسخهٔ نهایی فیلم',360,862,360,AQUA)
        # actual timeline boundaries, proportional six blocks; moving playhead
        rect(d,(52,926,668,1086),(27,29,44),22,outline=(74,70,102))
        colors=[(137,113,220),(93,151,195),(105,199,183),(127,167,210),(225,145,187),(184,156,242)]
        for j,col in enumerate(colors):
            x=68+j*97
            rect(d,(x,945,x+89,986),col,7)
            txt(d,f'C0{j+1}',x+44,957,16,INK,True,'center',True)
        # waveform panel, stylized animation clearly part of graphic
        for j in range(98):
            h=10+24*abs(math.sin(j*.77)*math.cos(j*.219+globalt*.8))
            x=69+j*5.9;d.line((x,1031-h/2,x,1031+h/2),fill=(143,224,208),width=2)
        x=68+(t/DURS[idx])*578;d.line((x,937,x,1057),fill=PAPER,width=2)
        txt(d,'۵۸ ثانیه، وضوح ۷۲۰، موسیقی اختصاصی',672,1112,26,MUTE,True)
    else:
        head(c,idx,'خروجی منتشر شد','یک نمونهٔ واقعی از همکاری انسان و هوش مصنوعی',t)
        card(c,'finale',53,326,272,485,t,False,LILAC,26)
        d=ImageDraw.Draw(c);panel(d,350,326,317,148,'یافته‌های ثبت‌شده','۴۲',AQUA);panel(d,350,495,317,148,'آزمون‌های متنی موفق','۱۶',LILAC);panel(d,350,664,317,148,'وضعیت','تایید نهایی',AQUA)
        rect(d,(52,882,668,1070),(32,34,52),24,outline=(98,89,138))
        txt(d,'GitHub',72,910,28,LILAC,True,'left',True)
        txt(d,'Zahed316/',72,959,29,PAPER,True,'left',True)
        txt(d,'omni-video-director',72,1003,29,PAPER,True,'left',True)
        txt(d,'ویدئو و مستندات پروژه',672,1101,29,MUTE,True)
    d=ImageDraw.Draw(c);footer(d,idx,t,globalt)
    return c

if __name__=='__main__':
    import sys
    if '--sample' in sys.argv:
        for i,v in enumerate(DURS):
            t=4.4 if i==6 else min(2,v-.1)
            draw_scene(i,t,sum(DURS[:i])+t).save(f'/tmp/Rosa-BTS-{i:02}.jpg',quality=90)
        sys.exit()
    out='Rosa-Behind-the-Scenes-720p.mp4'
    # Existing original score composed for the film; reuse it at a slightly faster pace.
    command=['ffmpeg','-hide_banner','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','Rosa-Original-Instrumental-60s.wav','-filter:a',f'atempo={60/(TOTAL/FPS):.9f},volume=1.83,afade=t=in:st=0:d=0.3,afade=t=out:st={TOTAL/FPS-1.0}:d=1','-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','-frames:v',str(TOTAL),'-shortest',out]
    proc=subprocess.Popen(command,stdin=subprocess.PIPE)
    frame_count=0;prev=None
    for i,dur in enumerate(DURS):
        n=round(dur*FPS)
        for f in range(n):
            t=f/FPS;im=draw_scene(i,t,frame_count/FPS)
            if i and f<6 and prev is not None:
                im=Image.blend(prev,im,ease((f+1)/6))
            if i==len(DURS)-1 and f>=n-8: im=Image.blend(im,Image.new('RGB',(W,H),INK),ease((f-(n-8)+1)/8))
            proc.stdin.write(im.tobytes());frame_count+=1
        prev=im
    proc.stdin.close();code=proc.wait()
    if code:raise RuntimeError(f'ffmpeg exit {code}')
    print(f'{frame_count} frames / {frame_count/FPS:.2f} seconds')
