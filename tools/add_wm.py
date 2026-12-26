# Adds the dim @omar_organtransplants watermark (same spot as the newer AI videos) to an older finished video.
# python3 tools/add_wm.py video/S1_AI35_cystoscopy.mp4  ->  video/S1_AI35_cystoscopy_wm.mp4 (sound copied as it is)
import sys,subprocess,glob
from PIL import Image,ImageDraw,ImageFont
src=open('tools/build_faq7vid.py').read()
import re
ff=[p for p in re.findall(r"['\"]([^'\"]+\.ttf)['\"]",src)]
ff=next((p for p in ff if glob.glob(p)),None) or subprocess.run(['fc-match','-f','%{file}','Source Sans 3:semibold'],capture_output=True,text=True).stdout
f=ImageFont.truetype(ff,34)
wm=Image.new('RGBA',(1080,1920),(0,0,0,0));ImageDraw.Draw(wm).text((64,1490),'@omar_organtransplants',font=f,fill=(255,255,255,105));wm.save('/home/claude/work7/wm.png')
for s in sys.argv[1:]:
    o=s.replace('.mp4','_wm.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-i','/home/claude/work7/wm.png','-filter_complex','[0:v][1:v]overlay=0:0,format=yuv420p[v]','-map','[v]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','copy','-movflags','+faststart',o],check=True)
    print(o)
