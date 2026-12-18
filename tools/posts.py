"""Static posts: carousels and single images, 1080x1350, white background, logo colors."""
import os, sys
from PIL import Image, ImageDraw
from common import *

W, H = 1080, 1350
M = 72

def base():
    return Image.new('RGBA', (W, H), WHITE + (255,))

def header(im, idx=None, total=None, on_color=False):
    im.alpha_composite(logo(62), (M, 70))
    if idx:
        t = '%d/%d' % (idx, total)
        f = font('Bold', 28)
        w = int(f.getlength(t)) + 44
        pill = rrect(w, 54, 27, fill=BTINT if not on_color else WHITE)
        d = ImageDraw.Draw(pill); d.text((22, 7), t, font=f, fill=CHAR)
        im.alpha_composite(pill, (W - M - w, 74))

def footer(im, swipe=True):
    d = ImageDraw.Draw(im)
    d.text((M, 1236), 'lakustore.id', font=font('Medium', 28), fill=GRAY)
    if swipe:
        f = font('Medium', 28)
        t = 'Geser'
        tw = f.getlength(t)
        x = W - M - tw - 40
        d.text((x, 1236), t, font=f, fill=CHAR)
        arrow(d, x + tw + 12, 1236 + 20, ORANGE, size=26, width=5)

def decor_content(im):
    paste_circle(im, 40, 120, 170, OTINT + (255,))
    paste_circle(im, 1010, 1330, 250, BTINT + (255,))

def finish(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.convert('RGB').save(path, quality=93, subsampling=0)

def title_block(im, text, y, size=84, lh=104, maxw=W - 2 * M, accent=ORANGE):
    d = ImageDraw.Draw(im)
    return draw_runs(d, M, y, text, font('Bold', size), CHAR, accent, maxw, lh)

def cover(path, chiptxt, title, idx, total, sub='Geser untuk lihat'):
    im = base()
    paste_circle(im, 1040, 70, 330, BLUE + (255,))
    paste_circle(im, 700, 330, 46, ORANGE + (255,))
    paste_circle(im, 30, 1330, 230, OTINT + (255,))
    header(im, idx, total, on_color=True)
    y = 520
    if chiptxt:
        im.alpha_composite(chip(chiptxt, ORANGE), (M, y)); y += 100
    else:
        y += 20
    y = title_block(im, title, y, size=84, lh=106, maxw=900)
    d = ImageDraw.Draw(im)
    d.text((M, y + 28), sub, font=font('Medium', 36), fill=GRAY)
    footer(im, swipe=False)
    d = ImageDraw.Draw(im)
    f = font('Medium', 28); t = 'Geser'; tw = f.getlength(t); x = W - M - tw - 40
    d.text((x, 1236), t, font=f, fill=CHAR); arrow(d, x + tw + 12, 1256, ORANGE, size=26, width=5)
    finish(im, path)

def step(path, num, text, idx, total, chiptxt=None):
    """big orange number + headline (number may be 'Hari 1-2')"""
    im = base(); decor_content(im); header(im, idx, total)
    d = ImageDraw.Draw(im)
    y = 290
    if num is not None:
        small = len(str(num)) > 2
        d.text((M - 6, y), str(num), font=font('Bold', 120 if small else 230), fill=ORANGE)
        y += 178 if small else 290
        if small:
            d.rounded_rectangle([M, y, M + 90, y + 10], 5, fill=ORANGE); y += 50
    else:
        if chiptxt:
            im.alpha_composite(chip(chiptxt, ORANGE), (M, 380)); y = 490
        else:
            d.rounded_rectangle([M, 500, M + 90, 510], 5, fill=ORANGE); y = 540
    if num is not None and not small:
        y += 0
    title_block(im, text, y, size=66, lh=88, accent=BLUE if False else ORANGE)
    footer(im)
    finish(im, path)

def chip_text(path, chiptxt, text, idx, total, color=ORANGE):
    im = base(); decor_content(im); header(im, idx, total)
    im.alpha_composite(chip(chiptxt, color), (M, 380))
    title_block(im, text, 490, size=66, lh=88)
    footer(im)
    finish(im, path)

def mythfact(path, myth, fact, idx, total):
    im = base(); decor_content(im); header(im, idx, total)
    f = font('Medium', 54)
    def card(label, text, fill, border, chipfill):
        lines = wrap_runs(parse_runs(text), f, 936 - 80)
        h = 40 + 56 + 24 + len(lines) * 74 + 36
        c = rrect(936, h, 36, fill=fill + (255,), outline=border + (255,), width=4)
        d = ImageDraw.Draw(c)
        c.alpha_composite(chip(label, chipfill, size=22, h=48, padx=22), (40, 34))
        draw_runs(d, 40, 34 + 48 + 22, text, f, CHAR, CHAR, 936 - 80, 74)
        return c
    c1 = card('MITOS', myth, OTINT, ORANGE, ORANGE)
    c2 = card('FAKTA', fact, BTINT, BLUE, BLUE)
    y = 220
    im.alpha_composite(c1, (M, y)); y += c1.height + 34
    im.alpha_composite(c2, (M, y))
    footer(im)
    finish(im, path)

def cta(path, headline, idx, total, button='lakustore.id', sub='Isi form kontak, link di bio'):
    im = base()
    paste_circle(im, 1010, 1300, 360, ORANGE + (255,))
    paste_circle(im, 300, 1420, 120, BLUE + (255,))
    paste_circle(im, 30, 150, 230, BTINT + (255,))
    header(im, idx, total)
    y = title_block(im, headline, 400, size=76, lh=98, accent=ORANGE)
    f = font('Bold', 46)
    bw = int(f.getlength(button)) + 120
    b = rrect(bw, 108, 54, fill=ORANGE + (255,))
    ImageDraw.Draw(b).text((60, 22), button, font=f, fill=CHAR)
    by = max(y + 60, 760)
    im.alpha_composite(b, (M, by))
    ImageDraw.Draw(im).text((M, by + 140), sub, font=font('Medium', 34), fill=GRAY)
    ImageDraw.Draw(im).text((M, 1236), 'lakustore.id', font=font('Medium', 28), fill=GRAY)
    finish(im, path)

# ---- single images ----
def image_text(path, chiptxt, title, sub, button=None):
    im = base()
    paste_circle(im, 1040, 70, 320, BLUE + (255,))
    paste_circle(im, 700, 330, 46, ORANGE + (255,))
    paste_circle(im, 30, 1330, 240, OTINT + (255,))
    im.alpha_composite(logo(62), (M, 70))
    y = 470
    im.alpha_composite(chip(chiptxt, ORANGE), (M, y)); y += 100
    y = title_block(im, title, y, size=80, lh=100, maxw=920)
    d = ImageDraw.Draw(im)
    y = draw_runs(d, M, y + 26, sub, font('Medium', 38), GRAY, GRAY, 880, 56)
    if button:
        f = font('Bold', 46); bw = int(f.getlength(button)) + 120
        b = rrect(bw, 108, 54, fill=ORANGE + (255,)); ImageDraw.Draw(b).text((60, 22), button, font=f, fill=CHAR)
        im.alpha_composite(b, (M, y + 50))
    ImageDraw.Draw(im).text((M, 1236), 'lakustore.id', font=font('Medium', 28), fill=GRAY)
    finish(im, path)

def formula(path):
    im = base(); decor_content(im)
    im.alpha_composite(logo(62), (M, 70))
    im.alpha_composite(chip('BONGKAR BIAYA', ORANGE), (M, 220))
    d = ImageDraw.Draw(im)
    d.text((M, 320), 'Untung bersih', font=font('Bold', 92), fill=BLUE)
    d.text((M, 440), '=', font=font('Bold', 80), fill=CHAR)
    rows = ['harga jual', '- komisi', '- biaya proses', '- logistik', '- promo', '- iklan', '- modal produk']
    y = 545
    for i, r in enumerate(rows):
        fill = OTINT if i == 0 else BTINT
        bar = rrect(600, 74, 20, fill=fill + (255,))
        im.alpha_composite(bar, (M, y))
        d.text((M + 30, y + 12), r, font=font('Bold' if i == 0 else 'Medium', 42), fill=CHAR)
        y += 87
    draw_runs(d, 700, 565, 'Hitung per channel, bukan hanya total omzet.', font('Medium', 32), GRAY, GRAY, 300, 46)
    d.text((M, 1236), 'lakustore.id', font=font('Medium', 28), fill=GRAY)
    finish(im, path)

SPECS = {
 'd11': ('carousels', [('cover','ALIHKAN TRAFFIC','Mitos vs fakta: [[toko online sendiri]]'),
          ('mf','Toko sendiri pasti sepi.','Traffic bisa datang dari audiens sosmed yang sudah kamu bangun'),
          ('mf','Urus kurir dan pembayaran itu ribet.','Di LakuStore.id sudah terhubung kurir, sistem resi, dan payment gateway'),
          ('mf','Harus tinggalkan marketplace.','Tidak, ini channel tambahan untuk margin dan pelanggan setia'),
          ('cta','Mulai tanpa ribet di [[lakustore.id]]')]),
 'd13': ('carousels', [('cover','KEMAMPUAN','Dari klik sampai resi: [[begini alurnya]]'),
          ('step',1,'Pembeli membuka toko dari link di bio'),('step',2,'Memilih produk dan checkout'),
          ('step',3,'Membayar lewat payment gateway'),('step',4,'Pesanan diteruskan ke kurir yang sudah terhubung'),
          ('step',5,'Resi tersedia untuk pelacakan'),
          ('cta','Alur sederhana, tanpa komisi marketplace. [[lakustore.id]]')]),
 'd14': ('carousels', [('cover','KEMAMPUAN','Pembayaran beres, [[kamu fokus jualan]]'),
          ('chip','MASALAH PEMBAYARAN MANUAL','Transfer, cek mutasi, konfirmasi satu per satu'),
          ('chip','SOLUSI','Pembayaran diproses lewat payment gateway yang sudah terhubung'),
          ('chip','HASILNYA','Waktu lebih banyak untuk produk dan pelanggan'),
          ('cta','Kenalan dengan [[lakustore.id]]')]),
 'd17': ('carousels', [('cover','BENEFIT PELANGGAN','3 cara memakai [[penghematan biaya platform]]'),
          ('step',1,'Voucher khusus pembeli dari sosmed'),('step',2,'Subsidi ongkir untuk order tertentu'),
          ('step',3,'Sisihkan sebagian jadi margin tambahan'),
          ('chip','TIPS','Tentukan porsi tiap pos sebelum promo dimulai'),
          ('cta','Mulai hitung di [[lakustore.id]]')]),
 'd22': ('carousels', [('cover','ALIHKAN TRAFFIC','Omnichannel sehat: [[tiap channel punya peran]]'),
          ('chip','MARKETPLACE','Jangkauan dan penemuan produk baru'),
          ('chip','SOSIAL MEDIA','Membangun brand dan audiens'),
          ('chip','TOKO SENDIRI','Margin lebih sehat dan pelanggan setia'),
          ('step',None,'Ukur kontribusi tiap channel setiap bulan'),
          ('cta','Lengkapi channel-mu di [[lakustore.id]]')]),
 'd24': ('carousels', [('cover','ALIHKAN TRAFFIC','Resolusi seller [[2027]]'),
          ('step',1,'Hitung margin bersih tiap channel'),('step',2,'Aktifkan toko sendiri'),
          ('step',3,'Arahkan traffic sosmed ke toko'),('step',4,'Bangun daftar pelanggan sendiri'),
          ('step',5,'Evaluasi tiap bulan'),
          ('cta','Mulai tahun baru dengan channel sendiri. [[lakustore.id]]')]),
 'd27': ('carousels', [('cover','ALIHKAN TRAFFIC','Bangun [[pelanggan setia]] di channel sendiri'),
          ('step',1,'Kenali pelangganmu dan kebutuhannya'),
          ('step',2,'Bagikan konten yang bermanfaat, bukan hanya promo'),
          ('step',3,'Beri alasan untuk kembali, misalnya voucher repeat order'),
          ('step',4,'Minta ulasan dan umpan balik'),
          ('cta','Mulai dari satu pembeli yang puas. [[lakustore.id]]')]),
 'd29': ('carousels', [('cover','KEMAMPUAN','Checklist launch toko sendiri dalam [[7 hari]]'),
          ('step','Hari 1-2','Produk, foto, deskripsi'),('step','Hari 3','Harga dan ongkir'),
          ('step','Hari 4','Pembayaran dan tes order'),('step','Hari 5-6','Konten pengumuman di sosmed'),
          ('step','Hari 7','Launch dan arahkan link bio'),
          ('cta','Butuh bantuan setup? Hubungi via [[lakustore.id]]')]),
}
IMAGES = {
 'd16': ('BENEFIT PELANGGAN','Biaya platform yang kamu hemat bisa jadi [[diskon untuk pelangganmu]]','Pelanggan dapat harga lebih baik, kamu tetap punya margin sehat.'),
 'd25': ('ALIHKAN TRAFFIC','Target 2027: bangun [[channel penjualan milik sendiri]]','Mulai dari satu produk, satu link, satu toko.'),
}

def build(day, out_root):
    folder, slides = SPECS[day]
    total = len(slides)
    for i, s in enumerate(slides, 1):
        p = os.path.join(out_root, folder, day, 's%02d.jpg' % i)
        k = s[0]
        if k == 'cover': cover(p, s[1], s[2], i, total)
        elif k == 'mf': mythfact(p, s[1], s[2], i, total)
        elif k == 'step': step(p, s[1], s[2], i, total)
        elif k == 'chip': chip_text(p, s[1], s[2], i, total)
        elif k == 'cta': cta(p, s[1], i, total)

if __name__ == '__main__':
    out = sys.argv[1]
    days = sys.argv[2:] or list(SPECS)
    for dd in days:
        if dd in SPECS: build(dd, out)
        elif dd in IMAGES: image_text(os.path.join(out, 'images', dd + '.jpg'), *IMAGES[dd])
        elif dd == 'd20': formula(os.path.join(out, 'images', 'd20.jpg'))
        elif dd == 'd30': image_text(os.path.join(out, 'images', 'd30.jpg'), 'KEMAMPUAN', 'Siap punya [[channel penjualan sendiri?]]', 'Kurir, resi, dan payment gateway sudah terhubung. Hubungi kami lewat halaman Kontak di lakustore.id', button='lakustore.id')
