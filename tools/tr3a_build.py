#!/usr/bin/env python3
"""Trial reels topic 3 (food), round 1: a new opening (still + slow push-in + voice) joined to the kept part of the original.
Number 2 (bananas) keeps the original sound but shows the banana only OUTSIDE the body (Omar, 28 Dec 2026).
usage: tr3a_build.py <n 1-4> <captions dir> <originals dir> <out dir>"""
import sys, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
# name, picture, original, keep from (s), zoom end, zoom centre x/y (0-1), add the watermark to the kept part, gain on the original (dB)
J = {1: ('tr3a_1_water', 'tr3a_p1_water.jpg', 'YA1_water_after.mp4', 4.4, 1.14, .5, .55, 1, 1.5),
     2: ('tr3a_2_bananas', 'tr3a_p2_banana_door.jpg', 'S0E7_no_bananas.mp4', 3.2, 1.10, .55, .55, 1, 2.4),
     3: ('tr3a_3_grapefruit', 'tr3a_p3_grapefruit.jpg', 'S1_AI45_grapefruit.mp4', 6.6333, 1.10, .92, .72, 0, 0),
     4: ('tr3a_4_hidden_salt', 'tr3a_p4_salt.jpg', 'S1_AI52_salt_part2.mp4', 4.4333, 1.12, .5, .5, 0, -1)}
# bananas: picture (None = original footage), from, to in the original, zoom start, zoom end, centre x/y, [(caption, from, to)]
B = [('tr3a_p2_banana_door.jpg', 3.2, 6.4, 1.18, 1.28, .42, .25, [('b1', 3.2, 6.4)]),
     (None, 6.4, 11.3333, 0, 0, 0, 0, []),
     ('lf1_heart_vertical.jpg', 11.3333, 15.5333, 1.0, 1.12, .5, .5, [('b3', 11.3333, 15.5333)]),
     ('tr3a_p2b_banana_shock.jpg', 15.5333, 18.5333, 1.10, 1.24, .5, .5, [('b4', 15.5333, 18.5333)]),
     ('tr3a_p2c_banana_kidney_door.jpg', 18.5333, 31.7, 1.0, 1.20, .5, .62,
      [('b5', 18.5333, 20.4), ('b6', 20.4, 24.5333), ('b7', 24.5333, 27.2), ('b8', 27.2, 29.1), ('b9', 29.1, 31.7)])]
n, caps, src, out = int(sys.argv[1]), *sys.argv[2:5]
name, pic, orig, t0, z, cx, cy, wm, gain = J[n]
ENC = ['-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18']
sh = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def zoom(z0, z1, x, y, N):
    e = f'{z0}+{z1-z0:.3f}*(1-pow(1-on/{N-1},2))'
    return f"scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,zoompan=z='{e}':x='(iw-iw/zoom)*{x}':y='(ih-ih/zoom)*{y}':d={N}:s=1080x1920:fps=30,unsharp=5:5:0.5"
voice = f'{R}work/audio/tr3a_l{n}.mp3'
if n == 4:  # the salt villain's voice is always processed the same way
    subprocess.run([sys.executable, f'{R}tools/villain_sound.py', 'voice', voice, f'{out}/l4v.wav'], check=True); voice = f'{out}/l4v.wav'
v = f'{out}/v{n}.wav'
tail = 'areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse'  # only the end is trimmed, never the first word
sh('-i', voice, '-af', f'aresample=44100,{tail},atempo=1.04,loudnorm=I=-17:TP=-2,aresample=44100', '-ac', '2', v)
N = round((dur(v) + .16) * 30); d = N / 30
body, wmk = f'{src}/{orig}', wm
if n == 2:
    parts = []
    for i, (p, a, b, z0, z1, x, y, cc) in enumerate(B):
        f = f'{out}/b{i}.mp4'; M = round(b * 30) - round(a * 30); parts.append(f)
        if p is None:
            sh('-i', body, '-vf', f'trim=start_frame={round(a*30)}:end_frame={round(b*30)},setpts=PTS-STARTPTS,setsar=1,format=yuv420p', '-an', *ENC, f)
        else:
            inp = ['-i', f'{R}scenes/{p}']; fc = f'[0:v]{zoom(z0, z1, x, y, M)}[k0]'
            for j, (c, s, e) in enumerate(cc):
                inp += ['-i', f'{caps}/{c}.png']; s0, e0 = round(s*30) - round(a*30), round(e*30) - round(a*30)
                fc += f";[k{j}][{j+1}:v]overlay=0:0:enable='between(n,{s0},{e0-1})'[k{j+1}]"
            sh(*inp, '-filter_complex', fc + f';[k{len(cc)}]trim=end_frame={M},setsar=1,format=yuv420p[v]', '-map', '[v]', *ENC, f)
    open(f'{out}/b.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
    sh('-f', 'concat', '-safe', '0', '-i', f'{out}/b.txt', '-ss', str(t0), '-i', body, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'pcm_s16le', '-shortest', f'{out}/body2.mov')
    body, t0 = f'{out}/body2.mov', 0
fc = (f"[0:v]{zoom(1, z, cx, cy, N)}[b];[b][1:v]overlay=0:0[c];[c][2:v]overlay=0:0,trim=end_frame={N},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v0];"
      f"[3:a]apad,atrim=0:{d:.4f},asetpts=PTS-STARTPTS[a0];"
      f"[4:v]trim=start={max(t0-.001,0)},setpts=PTS-STARTPTS" + ("[k];[k][2:v]overlay=0:0" + (":enable='not(between(t,3.2,8.12))'" if n == 2 else "") if wmk else "") + ",fps=30,setsar=1,format=yuv420p[v1];"
      f"[4:a]atrim=start={t0},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume={gain}dB,alimiter=limit=0.8:level=0,afade=t=in:d=0.01[a1];"
      "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
sh('-i', f'{R}scenes/{pic}', '-i', f'{caps}/c{n}.png', '-i', f'{caps}/wm.png', '-i', v, '-i', body, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', *ENC, '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{out}/{name}.mp4')
print(name, 'opening', round(d, 2), 'total', round(dur(f'{out}/{name}.mp4'), 2))
