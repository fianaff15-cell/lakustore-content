"""LakuStore.id brand rendering helpers. White background, logo colors only."""
import re
from PIL import Image, ImageDraw, ImageFont

ORANGE = (247, 148, 29)    # #F7941D logo "Laku"
BLUE = (41, 171, 226)      # #29ABE2 logo "Store"
WHITE = (255, 255, 255)
CHAR = (31, 41, 55)        # #1F2937 text
GRAY = (107, 114, 128)     # #6B7280 secondary text
LINE = (229, 231, 235)     # #E5E7EB
OTINT = (254, 241, 224)    # #FEF1E0
BTINT = (232, 246, 252)    # #E8F6FC

FD = '/usr/share/fonts/truetype/google-fonts/'
_fc = {}
def font(weight, size):
    k = (weight, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD + 'Poppins-%s.ttf' % weight, size)
    return _fc[k]

_logo = None
def logo(height):
    global _logo
    if _logo is None:
        im = Image.open('/home/claude/lakustore_render/logo_official.png').convert('RGBA')
        _logo = im.crop(im.getbbox())
    w = round(_logo.width * height / _logo.height)
    return _logo.resize((w, height), Image.LANCZOS)

SS = 3
def rrect(w, h, r, fill=None, outline=None, width=0):
    """Anti-aliased rounded rectangle as RGBA sprite."""
    im = Image.new('RGBA', (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * SS - 1, h * SS - 1], r * SS, fill=fill, outline=outline, width=width * SS)
    return im.resize((w, h), Image.LANCZOS)

def circle(d, fill):
    im = Image.new('RGBA', (d * SS, d * SS), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([0, 0, d * SS - 1, d * SS - 1], fill=fill)
    return im.resize((d, d), Image.LANCZOS)

def paste_circle(base, cx, cy, r, fill):
    s = circle(r * 2, fill)
    base.alpha_composite(s, (cx - r, cy - r)) if (cx - r >= 0 and cy - r >= 0 and cx + r <= base.width and cy + r <= base.height) else _paste_clip(base, s, cx - r, cy - r)

def _paste_clip(base, s, x, y):
    layer = Image.new('RGBA', base.size, (0, 0, 0, 0))
    layer.paste(s, (x, y))
    base.alpha_composite(layer)

def parse_runs(text):
    """'Mitos vs [[fakta]]' -> words with accent flag"""
    words = []
    parts = re.split(r'(\[\[.*?\]\])', text)
    for p in parts:
        acc = p.startswith('[[')
        p = p.strip('[]') if acc else p
        for w in p.split(' '):
            if w != '':
                words.append((w, acc))
    return words

def wrap_runs(words, fnt, maxw):
    lines, cur, curw = [], [], 0
    sp = fnt.getlength(' ')
    for w, acc in words:
        wl = fnt.getlength(w)
        add = wl if not cur else sp + wl
        if cur and curw + add > maxw:
            lines.append(cur); cur, curw = [(w, acc)], wl
        else:
            cur.append((w, acc)); curw += add
    if cur: lines.append(cur)
    return lines

def draw_runs(d, x, y, text, fnt, color, accent, maxw, line_h, anchor_center=False):
    """Draw wrapped text with [[accent]] runs. Returns bottom y."""
    lines = wrap_runs(parse_runs(text), fnt, maxw)
    sp = fnt.getlength(' ')
    for ln in lines:
        total = sum(fnt.getlength(w) for w, _ in ln) + sp * (len(ln) - 1)
        cx = x + (maxw - total) / 2 if anchor_center else x
        for w, acc in ln:
            d.text((cx, y), w, font=fnt, fill=accent if acc else color)
            cx += fnt.getlength(w) + sp
        y += line_h
    return y

def tracked(d, xy, text, fnt, fill, track=2):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += fnt.getlength(ch) + track
    return x

def tracked_width(text, fnt, track=2):
    return sum(fnt.getlength(c) + track for c in text) - track

def chip(text, fill, txt=CHAR, size=24, padx=26, h=56):
    f = font('Bold', size)
    w = int(tracked_width(text, f, 2)) + padx * 2
    im = rrect(w, h, h // 2, fill=fill)
    d = ImageDraw.Draw(im)
    tracked(d, (padx, (h - size * 1.45) / 2 + 1), text, f, txt, 2)
    return im

def arrow(d, x, y, color, size=22, width=4):
    """right arrow with head, left end at x, vertical centre y"""
    d.line([(x, y), (x + size, y)], fill=color, width=width)
    d.line([(x + size - 9, y - 9), (x + size, y), (x + size - 9, y + 9)], fill=color, width=width, joint='curve')
