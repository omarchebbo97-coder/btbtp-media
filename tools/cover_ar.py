#!/usr/bin/env python3
"""Unified Instagram cover (ARABIC) for AI reels, 1080x1920. Omar 22 Dec 2026.
usage: cover_ar.py covers_spec.json   (list of {id, src, headline, kind, t?})
src: image path, or a .mp4 (a clean frame is taken at t seconds).
Headline: fixed spot (y~400, above the characters), Readex Pro Arabic Bold, '|' = manual line break.
Colour strip per type at a fixed spot (y 1500), carrying the handle @omar_organtransplants (Omar, 22 Dec). Text is added in code, never by the image model.
Everything sits inside the 3:4 profile-grid crop (y 240-1680)."""
import sys, json, subprocess, os, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
FB = os.path.join(HERE, "fonts", "ReadexPro-Arabic-700.ttf")
FS = os.path.join(HERE, "fonts", "ReadexPro-Arabic-600.ttf")
COL = {"ai": ((232,192,100), (44,59,79), "حلقة ذكاء اصطناعي"),
       "real": ((94,134,104), (255,255,255), "عُمَر، فيديو حقيقي"),
       "carousel": ((44,59,79), (232,192,100), "كاروسيل")}
W, H = 1080, 1920
def load(src, t):
    if src.lower().endswith(".mp4"):
        tmp = tempfile.mktemp(suffix=".png")
        subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(t),"-i",src,"-frames:v","1",tmp], check=True)
        im = Image.open(tmp).convert("RGB"); os.remove(tmp); return im
    return Image.open(src).convert("RGB")
def make(src, head, out, kind="ai", t=1.0, cy=410, shift=0, minw=0):
    strip, strip_txt, label = COL[kind]
    im = load(src, t)
    r = max(W/im.width, H/im.height)
    im = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS)
    if r > 1.05: im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2))
    im = im.crop(((im.width-W)//2, (im.height-H)//2, (im.width-W)//2+W, (im.height-H)//2+H)).convert("RGBA")
    if shift:  # move the picture up so the title sits under his chin; navy panel fills below the strip
        b = Image.new("RGBA", (W, H), (44,59,79,255)); b.paste(im, (0, -shift)); b.paste((44,59,79,255), (0, 1570, W, H)); im = b
    ov = Image.new("RGBA", (W, H), (0,0,0,0)); d = ImageDraw.Draw(ov)
    f = ImageFont.truetype(FB, 92)
    lines = [l.strip() for l in head.split("|")]
    lh = 130; th = lh*len(lines)
    tw = max(d.textlength(l, font=f, direction="rtl", language="ar") for l in lines)
    tw = max(tw, minw)
    d.rounded_rectangle(((W-tw)/2-56, cy-th/2-34, (W+tw)/2+56, cy+th/2+34), radius=38, fill=(20,28,40,255 if kind=="real" else 218))  # solid on his videos: hides the old burned-in captions
    for i,l in enumerate(lines):
        d.text((W/2, cy-th/2+lh*i+lh/2), l, font=f, fill=(255,255,255,255), anchor="mm", direction="rtl", language="ar")
    sy = 1500
    d.rectangle((0, sy, W, sy+70), fill=strip+(255,))
    hf = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf", 42); hf.set_variation_by_name("Bold")
    d.text((W/2, sy+35), "@omar_organtransplants", font=hf, fill=strip_txt+(255,), anchor="mm")
    Image.alpha_composite(im, ov).convert("RGB").save(out, quality=93)
if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); os.makedirs("covers", exist_ok=True)
    for c in spec:
        make(c["src"], c["headline"], f"covers/{c['id']}_cover_ar.jpg", c.get("kind","ai"), c.get("t",1.0), c.get("cy",410), c.get("shift",0), c.get("minw",0))  # cy ~1290 for Omar talking: headline under his chin, never over the face
        print("ok", c["id"])
