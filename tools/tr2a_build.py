#!/usr/bin/env python3
"""Trial reels topic 2 (bladder and tubes), round 1: a new opening (still + slow push-in + voice) joined to the kept part of the original.
usage: tr2a_build.py <n 1-5> <captions dir> <originals dir> <out dir>"""
import sys, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
# name, picture, original, keep from (s), semitones up (only in 5, as the bladder sounds in the original), zoom end, zoom centre x/y (0-1), watermark on the original
J = {1: ('tr2a_1_camera', 'tr2a_p1_camera.jpg', 'S1_AI35_cystoscopy_wm.mp4', 18.1667, 0, 1.14, .55, .55, 0),
     2: ('tr2a_2_tube', 'tr2a_p2_tube_shoe.jpg', 'S1_AI36_catheter_wm.mp4', 9.4333, 0, 1.18, .5, .6, 0),
     3: ('tr2a_3_forgotten_stent', 'tr2a_p3_forgotten.jpg', 'S1_AI37_forgotten_stent_wm.mp4', 0, 0, 1.12, .45, .62, 0),
     4: ('tr2a_4_job', 'tr2a_p4_job.jpg', 'AI01_bladder_augmentation.mp4', 4.2, 0, 1.12, .52, .36, 1),
     5: ('tr2a_5_tap', 'tr2a_p5_tap.jpg', 'S1_AI58_the_toilet.mp4', 9.8667, 3.2, 1.12, .45, .7, 0)}
n, caps, src, out = int(sys.argv[1]), *sys.argv[2:5]
name, pic, orig, t0, st, z, cx, cy, wm = J[n]
sh = lambda *a: subprocess.run(a, check=True)
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
v = f'{out}/v{n}.wav'
p = 2 ** (st / 12)
wy = {4: -1290, 5: 130}.get(n, 0)  # 4: watermark at the top, the captions sit low. 5: opening only, clear of the bladder's face
tail = 'areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse'  # only the end is trimmed, never the first word
pitch = f'asetrate=44100*{p:.5f},aresample=44100,atempo={1/p:.5f},' if st else ''
sh('ffmpeg', '-v', 'error', '-y', '-i', f'{R}work/audio/tr2a_l{n}.mp3', '-af', f'aresample=44100,{pitch}{tail},atempo=1.04,loudnorm=I=-17:TP=-2,aresample=44100', '-ac', '2', v)
N = round((dur(v) + .16) * 30); d = N / 30
A = f'{out}/o{n}.mp4'
zp = f"scale=2160:3840:flags=lanczos,zoompan=z='1+{z-1:.3f}*(1-pow(1-on/{N-1},2))':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}':d={N}:s=1080x1920:fps=30,unsharp=5:5:0.5"
fc = (f"[0:v]{zp}[b];[b][1:v]overlay=0:0[c];[c][2:v]overlay=0:{wy},trim=end_frame={N},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v0];"
      f"[3:a]apad,atrim=0:{d:.4f},asetpts=PTS-STARTPTS[a0];"
      f"[4:v]trim=start={max(t0-.001,0)},setpts=PTS-STARTPTS" + (f"[k];[k][2:v]overlay=0:{wy}" if wm else "") + ",fps=30,setsar=1,format=yuv420p[v1];"
      f"[4:a]atrim=start={t0},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.01[a1];"
      "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
sh('ffmpeg', '-v', 'error', '-y', '-i', f'{R}scenes/{pic}', '-i', f'{caps}/c{n}.png', '-i', f'{caps}/wm.png', '-i', v, '-i', f'{src}/{orig}',
   '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{out}/{name}.mp4')
print(name, 'opening', round(d, 2), 'total', round(dur(f'{out}/{name}.mp4'), 2))
