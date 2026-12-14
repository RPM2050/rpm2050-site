"""Reusable media pipeline for RPM 2050 sites (RPM2050.com, SCE406.com, future Sweeney Creek sites).
Usage: python3 tools/make_media.py <source.jpg> <out-name> [--card x0,y0,x1,y1] [--widths 720,1200,2400]
Writes img/photo/<out-name>-<w>.webp and .jpg (never upscales). With --card, crops first (pixel box)."""
import sys, os
from PIL import Image
src,name=sys.argv[1],sys.argv[2]; args=sys.argv[3:]
widths=[720,1200,2400]; box=None
if "--widths" in args: widths=[int(x) for x in args[args.index("--widths")+1].split(",")]
if "--card" in args: box=tuple(int(x) for x in args[args.index("--card")+1].split(","))
im=Image.open(src).convert("RGB")
if box: im=im.crop(box)
os.makedirs("img/photo",exist_ok=True)
for w in widths:
    if w>im.size[0]: w=im.size[0]
    r=im.resize((w,round(w*im.size[1]/im.size[0])),Image.LANCZOS)
    r.save(f"img/photo/{name}-{w}.webp",quality=74,method=6); r.save(f"img/photo/{name}-{w}.jpg",quality=78,optimize=True,progressive=True)
print(name,im.size)
