#!/usr/bin/env python3
"""Trial reels topic 4 (medicines), round 1: a new opening (still + slow push-in + voice) joined to the kept part of the original.
usage: tr4a_build.py <n 1-4> <captions dir> <originals dir> <out dir>"""
import sys, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
# name, picture, original, kept parts [(from, to)] in s (to None = the end), zoom end, centre x/y (0-1), add the watermark to the kept part, gain (dB)
J = {1: ('tr4a_1_what_it_does', 'tr4a_p1_guard.jpg', 'S1_AI28_immune_guard.mp4', [(0, None)], 1.12, .5, .6, 1, 1.6),
     2: ('tr4a_2_side_effects', 'tr4a_p2_hair.jpg', 'S1_AI22_villains.mp4', [(0, 39.9667), (46.6333, None)], 1.12, .3, .6, 1, .9),  # without the numb thigh aside
     3: ('tr4a_3_late_dose', 'tr4a_p3_phone.jpg', 'S1_AI42_pill_bottle_shift.mp4', [(3.4333, None)], 1.12, .5, .6, 0, .8),
     4: ('tr4a_4_the_sheep', 'tr4a_p4_sheep.jpg', 'S1_AI56_the_sheep.mp4', [(2.2333, None)], 1.10, .5, .7, 0, 0)}
n, caps, src, out = int(sys.argv[1]), *sys.argv[2:5]
name, pic, orig, keep, z, cx, cy, wmk, gain = J[n]
sh = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
v = f'{out}/v{n}.wav'
sh('-i', f'{R}work/audio/tr4a_l{n}.mp3', '-af', 'aresample=44100,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse,atempo=1.04,loudnorm=I=-17:TP=-2,aresample=44100', '-ac', '2', v)
N = round((dur(v) + .16) * 30); d = N / 30
e = f'1+{z-1:.3f}*(1-pow(1-on/{N-1},2))'
fc = (f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,zoompan=z='{e}':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}':d={N}:s=1080x1920:fps=30,unsharp=5:5:0.5[b];"
      f"[b][1:v]overlay=0:0[c];[c][2:v]overlay=0:0,trim=end_frame={N},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v0];[3:a]apad,atrim=0:{d:.4f},asetpts=PTS-STARTPTS[a0];")
cat = '[v0][a0]'
for i, (a, b) in enumerate(keep, 1):
    tv = f'trim=start={max(a-.001,0)}' + (f':end={b-.001}' if b else ''); ta = f'atrim=start={a}' + (f':end={b}' if b else '')
    fc += (f"[4:v]{tv},setpts=PTS-STARTPTS" + (f"[k{i}];[k{i}][2:v]overlay=0:0" if wmk else "") + f",fps=30,setsar=1,format=yuv420p[v{i}];"
           f"[4:a]{ta},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume={gain}dB,alimiter=limit=0.8:level=0,afade=t=in:d=0.01[a{i}];")
    cat += f'[v{i}][a{i}]'
sh('-i', f'{R}scenes/{pic}', '-i', f'{caps}/c{n}.png', '-i', f'{caps}/wm.png', '-i', v, '-i', f'{src}/{orig}', '-filter_complex', fc + f'{cat}concat=n={len(keep)+1}:v=1:a=1[v][a]',
   '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{out}/{name}.mp4')
print(name, 'opening', round(d, 2), 'total', round(dur(f'{out}/{name}.mp4'), 2))
