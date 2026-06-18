"""Generate a QR code that opens the storybook on a phone.
Usage (from game/ folder):
    python tools/make_qr.py "http://192.168.18.32:5510/"
    python tools/make_qr.py "https://your-site.netlify.app/"
Writes qr.png (and qr-card.png with a caption) into the game/ folder.
"""
import sys, os
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # game/
url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:5510/"

# High error correction so a small logo / print smudges still scan.
qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_H, box_size=12, border=4)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color=(122, 46, 11), back_color="white").convert("RGB")  # brand brown on white
qr_path = os.path.join(HERE, "qr.png")
img.save(qr_path)
print("wrote", qr_path, img.size, "->", url)

# A friendly printable card: title + QR + url
def font(size):
    for name in ("arialbd.ttf", "arial.ttf", "seguiemj.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except Exception:
            continue
    return ImageFont.load_default()

title, scan = "Al Zubarah - A Treasure Storybook", "Scan to read"
fT, fS, fU = font(28), font(30), font(20)
measure = ImageDraw.Draw(Image.new("RGB", (1, 1)))
W = int(max(img.width, measure.textlength(title, font=fT) + 60,
            measure.textlength(url, font=fU) + 60))
card = Image.new("RGB", (W, img.height + 210), "white")
card.paste(img, ((W - img.width) // 2, 80))
d = ImageDraw.Draw(card)

def center(text, y, f, fill):
    d.text(((W - measure.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)

center(title, 28, fT, (122, 46, 11))
center(scan, img.height + 100, fS, (249, 115, 22))
center(url, img.height + 150, fU, (120, 120, 120))
card_path = os.path.join(HERE, "qr-card.png")
card.save(card_path)
print("wrote", card_path)
