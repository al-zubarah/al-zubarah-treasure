"""Generate PWA app icons for the storybook from the hoopoe art.
Run from the game/ folder:  python tools/make_icons.py
Produces icons/icon-192.png, icon-512.png, icon-512-maskable.png, apple-touch-180.png
"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # game/
ART = os.path.join(HERE, "art")
OUT = os.path.join(HERE, "icons")
os.makedirs(OUT, exist_ok=True)

# brand colors (ui-ux-pro-max desert palette)
TOP = (251, 146, 60)     # secondary orange
BOT = (249, 115, 22)     # primary orange
CREAM = (255, 247, 237)

def gradient(size, top, bot):
    img = Image.new("RGB", (size, size), top)
    for y in range(size):
        t = y / (size - 1)
        r = int(top[0] + (bot[0] - top[0]) * t)
        g = int(top[1] + (bot[1] - top[1]) * t)
        b = int(top[2] + (bot[2] - top[2]) * t)
        for x in range(size):
            img.putpixel((x, y), (r, g, b))
    return img

def make(size, pad_frac, rounded, fname):
    bg = gradient(size, TOP, BOT).convert("RGBA")
    # rounded square mask (for non-maskable, give it app-icon rounding)
    if rounded:
        mask = Image.new("L", (size, size), 0)
        d = ImageDraw.Draw(mask)
        r = int(size * 0.22)
        d.rounded_rectangle([0, 0, size, size], radius=r, fill=255)
        bg.putalpha(mask)
    # composite the hoopoe
    bird = Image.open(os.path.join(ART, "bird_fly1.png")).convert("RGBA")
    bw = int(size * (1 - pad_frac * 2))
    ratio = bird.height / bird.width
    bird = bird.resize((bw, int(bw * ratio)))
    x = (size - bird.width) // 2
    y = (size - bird.height) // 2
    bg.alpha_composite(bird, (x, y))
    bg.save(os.path.join(OUT, fname))
    print("wrote", fname, size)

make(192, 0.16, True, "icon-192.png")
make(512, 0.16, True, "icon-512.png")
make(512, 0.26, False, "icon-512-maskable.png")  # extra padding for safe zone
make(180, 0.16, True, "apple-touch-180.png")
print("done ->", OUT)
