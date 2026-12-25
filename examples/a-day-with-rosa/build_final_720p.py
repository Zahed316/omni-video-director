"""Approved R03 - lossless audio carry-through, 720p delivery upscale (not native 720p synthesis)."""
import subprocess
from pathlib import Path
FPS=24
files=[Path('C01-Pilot-P02-Approved-Original-Audio-360p.mp4')]+[Path(f'C0{i}-Preview-360p.mp4') for i in range(2,7)]
cuts=[(6,236),(4,240),(8,237),(5,235),(0,240),(0,240)]
overlaps=[0,5,0,0,6]
lengths=[e-s for s,e in cuts];starts=[0]
for k in range(1,len(cuts)):starts.append(starts[-1]+lengths[k-1]-overlaps[k-1])
total=starts[-1]+lengths[-1];runtime=total/FPS
cmd=['ffmpeg','-hide_banner','-y']
for f in files:cmd+=['-i',str(f)]
# Audio from the director-approved R03 MP4, packet-copy in final file.
cmd+=['-i','A-Day-with-Rosa-R03-360p.mp4']
fg=[]
for i,(s,e) in enumerate(cuts):
    fg.append(f'[{i}:v]trim=start_frame={s}:end_frame={e},setpts=PTS-STARTPTS,fps=24,setsar=1,format=yuv444p,settb=1/24[v{i}]')
fg+=['[v0][v1]concat=n=2:v=1:a=0,fps=24,settb=1/24[g1]','[v2][v3][v4]concat=n=3:v=1:a=0,fps=24,settb=1/24[g2]',
     f'[g1][g2]xfade=transition=fade:duration={overlaps[1]/FPS:.9f}:offset={starts[2]/FPS:.9f}[h1]',
     f'[h1][v5]xfade=transition=fade:duration={overlaps[4]/FPS:.9f}:offset={starts[5]/FPS:.9f}[h2]',
     f'[h2]trim=end_frame={total},setpts=PTS-STARTPTS,scale=720:1280:flags=lanczos,unsharp=5:5:0.22:3:3:0.0,ass=A-Day-with-Rosa-R03.fa.ass,fade=t=out:st={runtime-.43:.9f}:d=0.43,format=yuv420p[vout]']
cmd+=['-filter_complex_threads','1','-filter_complex',';'.join(fg),'-map','[vout]','-map','6:a:0','-c:v','libx264','-preset','medium','-crf','19','-profile:v','high','-r','24','-c:a','copy','-movflags','+faststart','-t',f'{runtime:.9f}','A-Day-with-Rosa-Final-720p.mp4']
subprocess.run(cmd,check=True)
