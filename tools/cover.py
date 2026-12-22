#!/usr/bin/env python3
"""Unified Instagram cover for AI reels. usage: cover.py scene.jpg "Headline" out.jpg [type]
1080x1920. Headline sits in the middle band (inside the 3:4 profile-grid crop, y 240-1680; fixed spot y~400, above the characters).
Colour strip per type: ai (gold), real (sage), carousel (navy). Text is added in code, never by the image model."""
import sys
from PIL import Image, ImageDraw, ImageFont
scene, head, out = sys.argv[1:4]
kind = sys.argv[4] if len(sys.argv) > 4 else "ai"
COL = {"ai": ((232,192,100), (44,59,79), "AI EPISODE"),
       "real": ((94,134,104), (255,255,255), "OMAR, REAL"),
       "carousel": ((44,59,79), (232,192,100), "CAROUSEL")}
strip, strip_txt, label = COL[kind]
W, H = 1080, 1920
im = Image.open(scene).convert("RGB")
# cover-fit to 1080x1920
r = max(W/im.width, H/im.height)
im = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS)
im = im.crop(((im.width-W)//2, (im.height-H)//2, (im.width-W)//2+W, (im.height-H)//2+H)).convert("RGBA")
F = "/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf"
def font(size, w="Bold"):
    f = ImageFont.truetype(F, size); f.set_variation_by_name(w); return f
ov = Image.new("RGBA", (W, H), (0,0,0,0)); d = ImageDraw.Draw(ov)
# headline: dark rounded plate, centred at y=960 area (fixed spot on every cover)
f = font(96)
lines = [l.strip() for l in head.split("|")]  # use | for a manual line break
lh = 112; th = lh*len(lines); tw = max(d.textlength(l, font=f) for l in lines)
cy = 400
x0, x1 = (W-tw)/2-50, (W+tw)/2+50; y0, y1 = cy-th/2-40, cy+th/2+40
d.rounded_rectangle((x0,y0,x1,y1), radius=36, fill=(20,28,40,215))
for i,l in enumerate(lines):
    d.text((W/2, cy-th/2+lh*i+lh/2), l, font=font(96), fill=(255,255,255,255), anchor="mm")
# colour strip with the type label, fixed spot
sy = 1500
d.rectangle((0, sy, W, sy+64), fill=strip+(255,))
d.text((W/2, sy+32), label, font=font(36), fill=strip_txt+(255,), anchor="mm")
Image.alpha_composite(im, ov).convert("RGB").save(out, quality=92)
