import io
import random

from PIL import Image, ImageChops, ImageDraw, ImageFilter

W, H = 1200, 900
BACK = (300, 200, 900, 620)


def _room(draw, wall, side, floor, ceiling):
    l, t, r, b = BACK
    draw.polygon([(0, 0), (W, 0), (r, t), (l, t)], fill=ceiling)
    draw.polygon([(0, 0), (l, t), (l, b), (0, H)], fill=side)
    draw.polygon([(W, 0), (r, t), (r, b), (W, H)], fill=side)
    draw.polygon([(0, H), (l, b), (r, b), (W, H)], fill=floor)
    draw.rectangle(BACK, fill=wall)


def _light(img, warm):
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    for i in range(40):
        k = i / 40
        md.ellipse((W * (0.5 - 0.9 + 0.9 * k), H * (0.25 - 0.9 + 0.9 * k), W * (0.5 + 0.9 - 0.9 * k), H * (0.25 + 0.9 - 0.9 * k)), fill=int(255 * k))
    mask = mask.filter(ImageFilter.GaussianBlur(60))
    glow = Image.new("RGB", (W, H), warm)
    dark = Image.new("RGB", (W, H), (20, 22, 26))
    img = Image.composite(Image.blend(img, glow, 0.12), Image.blend(img, dark, 0.28), mask)
    return img


def _shadow(img, box, strength=90):
    sh = Image.new("L", (W, H), 0)
    x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).ellipse((x0 - 20, y1 - 18, x1 + 20, y1 + 18), fill=strength)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    return Image.composite(Image.new("RGB", (W, H), (30, 30, 30)), img, sh)


def _noise(img, amount):
    rnd = random.Random(7)
    px = img.load()
    for _ in range(W * H // 6):
        x, y = rnd.randrange(W), rnd.randrange(H)
        r, g, b = px[x, y]
        d = rnd.randint(-amount, amount)
        px[x, y] = (max(0, min(255, r + d)), max(0, min(255, g + d)), max(0, min(255, b + d)))


def before(seed):
    rnd = random.Random(seed)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    _room(d, (150, 150, 146), (128, 128, 124), (110, 106, 100), (165, 165, 160))
    l, t, r, b = BACK
    d.rectangle((l + 220, t + 90, l + 380, t + 270), fill=(70, 78, 88))
    d.line([(l + 300, t + 90), (l + 300, t + 270)], fill=(50, 55, 60), width=4)
    for _ in range(6):
        x, y = rnd.randint(l, r), rnd.randint(t, b)
        pts = [(x, y)]
        for _ in range(5):
            x += rnd.randint(-25, 25)
            y += rnd.randint(8, 30)
            pts.append((x, y))
        d.line(pts, fill=(95, 95, 92), width=2)
    d.line([(600, 0), (600, 120)], fill=(40, 40, 40), width=3)
    d.ellipse((585, 120, 615, 150), fill=(250, 235, 170))
    for _ in range(14):
        x, y = rnd.randint(150, 1050), rnd.randint(700, 860)
        s = rnd.randint(12, 40)
        d.polygon([(x, y), (x + s, y - s // 2), (x + s * 2, y), (x + s, y + s // 3)], fill=(rnd.randint(80, 120),) * 3)
    d.rectangle((820, 640, 960, 760), fill=(170, 160, 140))
    d.rectangle((830, 650, 950, 700), fill=(190, 180, 160))
    _noise(img, 18)
    img = _light(img, (255, 240, 210))
    return img.filter(ImageFilter.GaussianBlur(0.6))


def _window(d, x, y, w, h):
    d.rectangle((x - 8, y - 8, x + w + 8, y + h + 8), fill=(245, 245, 245))
    d.rectangle((x, y, x + w, y + h), fill=(186, 220, 245))
    d.polygon([(x, y + h), (x + w * 0.4, y + h * 0.55), (x + w * 0.7, y + h * 0.75), (x + w, y + h * 0.6), (x + w, y + h)], fill=(150, 196, 150))
    d.line([(x + w // 2, y), (x + w // 2, y + h)], fill=(245, 245, 245), width=6)


def _laminate(d, base):
    l, t, r, b = BACK
    for i in range(0, 13):
        x0 = l + (r - l) * i / 12
        x1 = W * i / 12
        d.line([(x0, b), (x1, H)], fill=tuple(max(0, c - 18) for c in base), width=2)


def _plant(d, x, y):
    d.rectangle((x, y, x + 50, y + 60), fill=(240, 240, 236))
    for dx, dy in [(-30, -70), (0, -95), (30, -75), (-15, -50), (20, -45)]:
        d.ellipse((x + 25 + dx - 22, y + dy - 22, x + 25 + dx + 22, y + dy + 22), fill=(76, 140, 90))


def after(kind, wall, accent):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    side = tuple(max(0, c - 22) for c in wall)
    floor = (196, 160, 120) if kind != "bath" else (225, 225, 228)
    _room(d, wall, side, floor, (250, 250, 248))
    l, t, r, b = BACK
    if kind == "bath":
        for gx in range(l, r, 50):
            d.line([(gx, t), (gx, b)], fill=tuple(c - 12 for c in wall), width=2)
        for gy in range(t, b, 50):
            d.line([(l, gy), (r, gy)], fill=tuple(c - 12 for c in wall), width=2)
    else:
        _laminate(d, floor)
    d.rectangle((l, b - 10, r, b), fill=(250, 250, 248) if kind != "bath" else tuple(c - 20 for c in wall))
    for cx in (450, 600, 750):
        d.ellipse((cx - 14, 60, cx + 14, 74), fill=(255, 250, 220))
    if kind == "living":
        _window(d, l + 60, t + 70, 180, 200)
        d.rounded_rectangle((l + 290, b - 170, r - 40, b - 20), 18, fill=accent)
        d.rounded_rectangle((l + 290, b - 230, r - 40, b - 130), 18, fill=tuple(max(0, c - 25) for c in accent))
        d.rectangle((l + 330, t + 60, r - 80, t + 200), fill=(240, 236, 228))
        d.rectangle((l + 345, t + 75, r - 95, t + 185), fill=(120, 150, 175))
        _plant(d, 1010, 700)
    elif kind == "kitchen":
        d.rectangle((l, b - 150, r, b), fill=(245, 245, 242))
        d.rectangle((l, b - 165, r, b - 150), fill=accent)
        for x in range(l + 10, r, 120):
            d.rectangle((x, b - 140, x + 105, b - 10), outline=(215, 215, 210), width=3)
        d.rectangle((l, t + 30, r, t + 160), fill=(245, 245, 242))
        for x in range(l + 10, r, 120):
            d.rectangle((x, t + 40, x + 105, t + 150), outline=(215, 215, 210), width=3)
        d.rectangle((l, t + 160, r, b - 165), fill=tuple(min(255, c + 15) for c in accent))
    elif kind == "bath":
        d.rounded_rectangle((l + 40, b - 140, l + 380, b - 10), 40, fill=(252, 252, 252), outline=(220, 220, 220), width=4)
        d.rectangle((r - 170, t + 120, r - 50, t + 250), fill=(230, 240, 245), outline=(210, 210, 210), width=6)
        d.rounded_rectangle((r - 190, b - 160, r - 30, b - 10), 12, fill=accent)
        d.ellipse((r - 150, b - 190, r - 70, b - 150), fill=(252, 252, 252))
    elif kind == "bedroom":
        _window(d, r - 220, t + 70, 160, 200)
        d.rectangle((l + 60, b - 260, l + 400, b - 140), fill=tuple(max(0, c - 30) for c in accent))
        d.rounded_rectangle((l + 40, b - 150, l + 420, b - 10), 14, fill=(250, 250, 250))
        d.rounded_rectangle((l + 40, b - 110, l + 420, b - 10), 14, fill=accent)
        d.rounded_rectangle((l + 70, b - 180, l + 200, b - 140), 12, fill=(255, 255, 255))
        d.rounded_rectangle((l + 260, b - 180, l + 390, b - 140), 12, fill=(255, 255, 255))
    elif kind == "office":
        _window(d, l + 40, t + 60, 220, 220)
        d.rectangle((l + 300, b - 130, r - 40, b - 110), fill=(150, 110, 80))
        d.rectangle((l + 320, b - 110, l + 335, b - 10), fill=(90, 90, 90))
        d.rectangle((r - 75, b - 110, r - 60, b - 10), fill=(90, 90, 90))
        d.rectangle((l + 420, b - 260, l + 600, b - 140), fill=(40, 45, 55))
        d.rectangle((l + 500, b - 140, l + 520, b - 130), fill=(40, 45, 55))
        d.rounded_rectangle((l + 440, b - 100, l + 560, b - 30), 12, fill=accent)
        _plant(d, 1000, 690)
    elif kind == "hall":
        d.rectangle((l + 40, t + 60, l + 200, b), fill=(150, 110, 80))
        d.ellipse((l + 175, t + 250, l + 190, t + 265), fill=(220, 200, 150))
        d.rounded_rectangle((r - 230, t + 70, r - 60, t + 300), 80, fill=(225, 235, 240), outline=(200, 190, 170), width=6)
        d.rectangle((r - 260, b - 110, r - 30, b - 10), fill=accent)
        _plant(d, 260, 700)
    furniture = {
        "living": (l + 290, b - 230, r - 40, b - 20),
        "kitchen": (l, b - 150, r, b),
        "bath": (l + 40, b - 140, l + 380, b - 10),
        "bedroom": (l + 40, b - 150, l + 420, b - 10),
        "office": (l + 300, b - 130, r - 40, b - 10),
        "hall": (r - 260, b - 110, r - 30, b - 10),
    }
    img = _shadow(img, furniture[kind])
    d = ImageDraw.Draw(img)
    if kind in ("living", "bedroom", "office"):
        patch = Image.new("L", (W, H), 0)
        ImageDraw.Draw(patch).polygon([(l + 80, b + 10), (l + 300, b + 10), (l + 380, H - 60), (l + 60, H - 60)], fill=60)
        patch = patch.filter(ImageFilter.GaussianBlur(30))
        img = Image.composite(Image.new("RGB", (W, H), (255, 248, 225)), img, patch)
    return _light(img, (255, 246, 228))


def to_file(img):
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=85)
    return buf.getvalue()
