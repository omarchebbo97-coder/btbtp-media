#!/usr/bin/env python3
"""Paste the real labelled bottle (refs/bottle_prograf_cut.png) into a picture. usage: tr4a_paste_bottle.py in.jpg out.jpg centre_x bottom_y height [tilt] [warm 0-1]"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/refs/'
src, out, cx, by, h = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:6]); tilt = float(sys.argv[6]) if len(sys.argv) > 6 else 0
S = 2; im = Image.open(src).convert('RGB'); im = im.resize((im.width*S, im.height*S), Image.LANCZOS)
b = Image.open(R + 'bottle_prograf_cut.png'); H = int(h*S); b = b.resize((round(b.width*H/b.height), H), Image.LANCZOS)
if tilt: b = b.rotate(tilt, Image.BICUBIC, expand=True)
x, y = round(cx*S - b.width/2), round(by*S - b.height)
sh = Image.new('L', im.size, 0); d = ImageDraw.Draw(sh); w = b.width
d.ellipse((x + .02*w, by*S - .13*w, x + 1.02*w, by*S + .07*w), fill=150)
im.paste(Image.new('RGB', im.size, (60, 20, 14)), (0, 0), sh.filter(ImageFilter.GaussianBlur(w*.05)))
im.paste(b, (x, y), b); im.save(out, quality=95)
