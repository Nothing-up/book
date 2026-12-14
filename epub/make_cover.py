"""Make the epub cover (D16): the Risso-style card-table art from the Atlas generator when cover-art.png is
beside this script, set full bleed with the title and the two names in white on its dark foot; else a drawn
hand of cards on a plain page. Usage: make_cover.py out.jpg "Title" "Subtitle"   (pass "" for no subtitle) """
import sys, math
from PIL import Image, ImageDraw, ImageFont

out, title, subtitle = sys.argv[1:4]
W, H = 1600, 2560
bg = (246, 242, 233)
ink = (28, 30, 34)
rule = (120, 110, 95)
red = (156, 38, 36)
card_face = (252, 250, 244)
img = Image.new("RGB", (W, H), bg)
d = ImageDraw.Draw(img)

def font(size, bold=False, name=None, index=0):
    font_dirs = (
        "/System/Library/Fonts/Supplemental/",
        "/System/Library/Fonts/",
        "/usr/share/fonts/truetype/liberation/",
        "/usr/share/fonts/truetype/dejavu/",
    )
    if name:
        for base in font_dirs:
            try:
                return ImageFont.truetype(base + name, size, index=index)
            except OSError:
                continue
    for n, idx in [
        ("Baskerville.ttc", 4 if bold else 0),
        ("Georgia Bold.ttf" if bold else "Georgia.ttf", 0),
        ("LiberationSerif-Bold.ttf" if bold else "LiberationSerif-Regular.ttf", 0),
        ("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf", 0),
    ]:
        for base in font_dirs:
            try:
                return ImageFont.truetype(base + n, size, index=idx)
            except OSError:
                continue
    return ImageFont.load_default()

def centred(text, y, f, fill=ink, tracking=0):
    if tracking == 0:
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=fill)
        return y + f.size
    widths = [d.textlength(ch, font=f) for ch in text]
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    x = (W - total_w) / 2
    for ch, cw in zip(text, widths):
        d.text((x, y), ch, font=f, fill=fill)
        x += cw + tracking
    return y + f.size

def wrapped(text, y, f, maxw, fill=ink, gap=1.15, tracking=0):
    words, line = text.split(), ""
    for w_ in words:
        t = (line + " " + w_).strip()
        if d.textlength(t, font=f) > maxw and line:
            y = centred(line, y, f, fill, tracking=tracking) + int(f.size * (gap - 1)); line = w_
        else:
            line = t
    if line:
        y = centred(line, y, f, fill, tracking=tracking)
    return y

# The cover art: cover-art.png beside this script (full-bleed 2:3 Risso noir ink in restrained house colour,
# which degrades cleanly to monochrome on e-ink Kindles). Without it, a drawn hand of cards.
import os
art_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cover-art.png")
FULL_BLEED = os.path.exists(art_path)
if FULL_BLEED:
    # Full bleed: set the art full width from the top edge and smoothly fade the lower third into pure black
    # so the title block sits naturally in the dark foot without cutting off the scene.
    art = Image.open(art_path).convert("RGB")
    ah = int(round(art.height * W / art.width))
    art = art.resize((W, ah), Image.LANCZOS)
    img = Image.new("RGB", (W, H), (0, 0, 0))
    img.paste(art, (0, 0))
    fade_start = int(H * 0.53)
    fade_end = int(H * 0.67)
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    for yy in range(fade_start, H):
        if yy >= fade_end:
            val = 255
        else:
            t = (yy - fade_start) / max(1, fade_end - fade_start)
            val = int(255 * t * t * (3 - 2 * t))
        fd.line([(0, yy), (W, yy)], fill=val)
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, fade)
    d = ImageDraw.Draw(img)
    ivory = (246, 241, 231)
    cream = (214, 207, 194)
    brass = (186, 146, 86)
    muted = (165, 158, 147)
    ink = ivory; rule = muted
    y_art_end = 1735
else:
    suit_font = font(150, name="Arial Unicode.ttf")
    rank_font = font(120, bold=True)
    cards = [("A", "\u2660", ink), ("K", "\u2665", red), ("10", "\u2666", red), ("7", "\u2663", ink), ("2", "\u2660", ink)]
    cw, ch = 420, 600
    pivot = (W // 2, 1150)
    for i, (rank, suit, colour) in enumerate(cards):
        layer = Image.new("RGBA", (cw + 40, ch + 40), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([20, 20, cw + 20, ch + 20], radius=28, fill=card_face, outline=rule, width=4)
        ld.text((50, 40), rank, font=rank_font, fill=colour)
        ld.text((50, 160), suit, font=font(90, name="Arial Unicode.ttf"), fill=colour)
        sw = ld.textlength(suit, font=suit_font)
        ld.text(((cw + 40 - sw) / 2, ch / 2 - 40), suit, font=suit_font, fill=colour)
        angle = -34 + i * 17
        rot = layer.rotate(angle, resample=Image.BICUBIC, expand=True)
        r = 640
        cx = pivot[0] + r * math.sin(math.radians(angle))
        cy = pivot[1] - r * math.cos(math.radians(angle)) + 60
        img.paste(rot, (int(cx - rot.width / 2), int(cy - rot.height / 2)), rot)
    y_art_end = 1250

y = y_art_end + 70
if FULL_BLEED:
    title_upper = title.upper()
    if subtitle.strip():
        size = 148
        while size > 80 and d.textlength(title_upper, font=font(size, bold=True)) + 14 * max(0, len(title_upper) - 1) > W - 200:
            size -= 2
        centred(title_upper, y, font(size, bold=True), fill=ivory, tracking=14)
        y += 176
        # Baskerville Italic (index 2 on macOS Baskerville.ttc)
        sub_f = font(58, name="Baskerville.ttc", index=2)
        y = wrapped(subtitle, y, sub_f, W - 700, fill=cream, gap=1.18, tracking=1)
    else:
        y = wrapped(title_upper, y + 30, font(148, bold=True), W - 200, fill=ivory, gap=1.08, tracking=14)
    y += 50
    cx = W // 2
    d.line([(cx - 190, y), (cx - 18, y)], fill=brass, width=2)
    d.line([(cx + 18, y), (cx + 190, y)], fill=brass, width=2)
    d.polygon([(cx, y - 6), (cx + 6, y), (cx, y + 6), (cx - 6, y)], fill=brass)
    y += 56
    centred("GEMINI", y, font(74, name="Baskerville.ttc", index=1), fill=ivory, tracking=16)
    y += 96
    centred("with Justin Trollip, Head of Metaphors", y, font(44, name="Baskerville.ttc", index=0), fill=muted, tracking=2)
else:
    d.line([(240, y), (W - 240, y)], fill=rule, width=3)
    y += 60
    y = wrapped(title, y, font(140, bold=True), W - 240, gap=1.05)
    y += 24
    y = wrapped(subtitle, y, font(56), W - 300, fill=rule)
    y += 50
    d.line([(600, y), (W - 600, y)], fill=rule, width=2)
    y += 50
    y = centred("Gemini", y, font(88, bold=True))
    y = centred("author", y + 6, font(44), fill=rule)
    y += 40
    y = centred("Justin Trollip", y, font(72, bold=True))
    y = centred("Head of Metaphors", y + 6, font(44), fill=rule)
img.save(out, "JPEG", quality=90)
print(out, img.size)
