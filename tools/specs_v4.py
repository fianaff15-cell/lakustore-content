"""Reels L1-L7 (days 22, 24-29), built 29 Dec 2026 from the kitabedah.id review.
Rules: question hook on frame 0, one checkable number with its source in the footer,
one own-store step per Reel, LakuStore only in the last beat, save/send ending.
Same renderer as v2/v3 (reels_v2.py). Beat times are ElevenLabs word start times (seconds, before tempo).
Voice: ElevenLabs "Nara - Clear, Professional" (kpuGiOkiaFKT5KG9iFbD), eleven_v4, one take each; mp3 in vo4/.
Usage:
  python3 -c "import specs_v4, reels_v2; reels_v2.render(specs_v4.SPECS['d22'](), 'vo4/L1.mp3', '../reels/d22.mp4')"
"""
from reels_v2 import Beat, text_img, badge, phone_card, W, RED, GREEN
from common import ORANGE, BLUE, CHAR, GRAY, OTINT, BTINT
from specs_v2 import T, end_soft, C


def d22():  # L1, Dec 30: link in bio
    return dict(tempo=1.08, foot='Biaya proses Rp1.250/transaksi. Bisnis.com, 21 Mei 2026', beats=[
        (0, Beat([(T(('Pembeli dari IG,', 96, CHAR), ('kok tetap bayar', 120, CHAR), ('komisi', 150, RED), ('marketplace?', 130, RED)), C, 860, None)], sfx=False)),
        (2.08, Beat([(phone_card('Link di bio kamu', ['ke marketplace'], RED), C, 860, None)])),
        (4.88, Beat([(T(('Tiap pesanan', 110, CHAR), ('kena komisi', 130, RED)), C, 700, None),
                     (T(('+ Rp1.250', 170, ORANGE), ('biaya proses', 90, CHAR, 'Medium')), C, 1100, 7.6)], bg=OTINT)),
        (10.76, Beat([(T(('Yang cari', 110, CHAR), ('pembelinya?', 120, CHAR), ('KAMU SENDIRI.', 140, ORANGE)), C, 880, None)])),
        (13.32, Beat([(T(('Ganti 1 link', 140, CHAR), ('ke toko sendiri.', 120, BLUE)), C, 880, None)])),
        (15.72, Beat([(phone_card('LakuStore', ['Link bio', 'langsung checkout'], BLUE), C, 860, None)], bg=BTINT)),
    ], end=end_soft('Cek link bio kamu.', 'Simpan, kirim ke temen yang', 'link bionya masih ke marketplace.'))


def d24():  # L2, Jan 1: checkout payment
    return dict(tempo=1.08, foot='MDR QRIS 0% s.d. Rp100.000, semua merchant. Bank Indonesia', beats=[
        (0, Beat([(T(('Bayar Rp100.000', 120, CHAR), ('pakai QRIS.', 140, BLUE)), C, 720, None),
                  (T(('Kepotong', 130, ORANGE), ('berapa?', 150, ORANGE)), C, 1130, 2.8)], sfx=False)),
        (4.8, Beat([(T(('Sejak 1 Okt 2026', 90, GRAY, 'Medium')), C, 560, None),
                    (T(('MDR 0%', 200, GREEN)), C, 800, 7.44),
                    (T(('transaksi s.d. Rp100.000', 76, CHAR)), C, 1010, 8.16),
                    (T(('kata Bank Indonesia', 66, GRAY, 'Medium')), C, 1150, 10.44)], bg=BTINT)),
        (11.92, Beat([(T(('Di marketplace?', 120, CHAR), ('tetap kena komisi.', 110, RED)), C, 880, None)])),
        (15.84, Beat([(T(('Tahun baru:', 110, CHAR), ('terima QRIS', 140, BLUE), ('di toko sendiri.', 110, CHAR)), C, 880, None)], bg=OTINT)),
        (18.88, Beat([(phone_card('Checkout LakuStore', ['QRIS siap'], BLUE), C, 820, None),
                      (badge('check', 120), C, 1180, 20.28)], bg=BTINT)),
    ], end=end_soft('Mulai tahun ini.', 'Kirim ke temen yang masih', 'bayar komisi tiap order kecil.'))


def d25():  # L3, Jan 2: what a store costs over a year
    return dict(tempo=1.10, foot='Admin 10% = contoh (Shopee 2,5-11,7%). Bisnis.com, 21 Mei 2026', beats=[
        (0, Beat([(T(('Omzet', 110, CHAR), ('Rp10 JUTA', 170, ORANGE), ('sebulan.', 110, CHAR)), C, 720, None),
                  (T(('Dihitung 12 bulan.', 84, GRAY, 'Medium')), C, 1130, 1.28)], sfx=False)),
        (2.16, Beat([(phone_card('Marketplace', ['Admin 10%', '= Rp1 juta / bulan'], ORANGE), C, 760, None),
                     (T(('Setahun: Rp12 JUTA', 104, RED)), C, 1190, 6.64)], bg=OTINT)),
        (8.56, Beat([(phone_card('Toko sendiri', ['Rp249rb / bulan'], BLUE), C, 760, None),
                     (T(('Setahun: \u00b1Rp3 juta', 104, GREEN)), C, 1140, 12.28)], bg=BTINT)),
        (14.56, Beat([(T(('Belum ongkir', 110, CHAR), ('& biaya bayar.', 110, CHAR)), C, 720, None),
                      (T(('Tapi selisihnya', 100, ORANGE), ('kelihatan.', 120, ORANGE)), C, 1060, 16.52)])),
        (18.56, Beat([(phone_card('Marketplace', ['Buat dicari orang'], ORANGE), C, 720, None),
                      (phone_card('Pelanggan balik', ['Ke toko sendiri'], BLUE), C, 1120, 20.8)])),
        (23.52, Beat([(T(('Paket Pro LakuStore', 90, CHAR), ('Rp249rb/bulan', 140, BLUE), ('belum pajak', 66, GRAY, 'Medium')), C, 880, None)], bg=BTINT)),
    ], end=end_soft('Hitung pakai omzetmu.', 'Simpan, kirim ke partner', 'bisnis yang pegang angka.'))


def d26():  # L4, Jan 3: payment confirmation
    return dict(tempo=1.08, foot='10 order sehari = contoh', beats=[
        (0, Beat([(phone_card('Chat pembeli', ['"Udah transfer ya, Kak."'], BLUE), C, 860, None)], sfx=False)),
        (1.52, Beat([(T(('Buka m-banking.', 110, CHAR)), C, 640, None),
                     (T(('Cari nominal.', 110, CHAR)), C, 860, 3.24),
                     (T(('Cocokin nama.', 110, ORANGE)), C, 1080, 4.2)])),
        (5.52, Beat([(T(('10 order', 170, ORANGE), ('= 10x begitu.', 120, CHAR)), C, 880, None)], bg=OTINT)),
        (8.48, Beat([(badge('x', 120), C, 600, None),
                     (T(('1 salah cocok,', 110, CHAR), ('paket nyasar.', 130, RED)), C, 900, None)])),
        (11.84, Beat([(phone_card('Payment gateway', ['Status bayar otomatis'], GREEN), C, 760, None),
                      (T(('Kamu tinggal', 100, CHAR), ('packing.', 140, BLUE)), C, 1150, 16.32)])),
        (17.8, Beat([(phone_card('LakuStore', ['Pembayaran terhubung'], BLUE), C, 820, None),
                     (badge('check', 120), C, 1180, 19.68)], bg=BTINT)),
    ], end=end_soft('Stop cek mutasi.', 'Kirim ke temen yang', 'masih cek mutasi tiap jam.'))


def d27():  # L5, Jan 4: courier and label
    return dict(tempo=1.08, foot='TikTok Shop, maks. Rp5.060/pesanan sejak 1 Mei 2026. Bisnis.com', beats=[
        (0, Beat([(T(('Kirim dari', 110, CHAR), ('toko sendiri?', 140, BLUE)), C, 700, None),
                  (T(('Bandingin ongkir', 100, CHAR), ('satu-satu?', 130, RED)), C, 1110, 3.8)], sfx=False)),
        (5.52, Beat([(T(('Di marketplace:', 90, GRAY, 'Medium'), ('biaya logistik', 110, CHAR), ('s.d. Rp5.060', 150, ORANGE), ('per pesanan', 90, CHAR)), C, 880, None)], bg=OTINT)),
        (12.08, Beat([(T(('Di toko sendiri,', 110, CHAR), ('kamu pilih', 130, BLUE), ('kurirnya.', 130, BLUE)), C, 880, None)])),
        (14.96, Beat([(phone_card('Agregator kurir LakuStore', ['Ongkir dipilihin', 'Resi langsung jadi'], BLUE), C, 860, None)], bg=BTINT)),
        (19.72, Beat([(T(('Kamu?', 150, BLUE)), C, 680, None),
                      (T(('Tinggal', 96, CHAR), ('tempel label.', 140, ORANGE)), C, 1000, 20.08)])),
    ], end=end_soft('Simpan dulu.', 'Kirim ke temen yang masih', 'pusing ngirim paket.'))


def d28():  # L6, Jan 5: repeat buyers
    return dict(tempo=1.08, foot='">30%": seller kepada Katadata, 2026', beats=[
        (0, Beat([(T(('Buka toko sendiri,', 100, CHAR), ('tinggalin', 130, CHAR), ('marketplace?', 130, ORANGE)), C, 760, None),
                  (T(('JANGAN.', 160, RED)), C, 1150, 3.2)], sfx=False)),
        (4.4, Beat([(T(('Potongan bisa', 100, CHAR), ('tembus >30%', 160, RED), ('promo + iklan + affiliate', 66, GRAY, 'Medium')), C, 880, None)], bg=OTINT)),
        (10.72, Beat([(phone_card('Marketplace', ['Tempat orang nyari'], ORANGE), C, 860, None)])),
        (13.6, Beat([(phone_card('Toko sendiri', ['Pelanggan yang balik'], BLUE), C, 760, None),
                     (T(('+ voucher', 110, GREEN), ('repeat order', 110, GREEN)), C, 1140, 16.16)])),
        (19.36, Beat([(phone_card('LakuStore', ['Data pelanggan', 'di tokomu'], BLUE), C, 860, None)], bg=BTINT)),
    ], end=end_soft('Pindahin yang balik.', 'Kirim ke temen yang', 'mau pindah total.'))


def d29():  # L7, Jan 6: first test order
    steps = [('1. Klik link bio', 8.32), ('2. Checkout', 9.44), ('3. Bayar', 10.32), ('4. Cek resi', 10.96)]
    items = [(T((s, 96, CHAR)), C, 560 + i * 170, None if i == 0 else t) for i, (s, t) in enumerate(steps)]
    return dict(tempo=1.08, foot='Uji coba gratis 14 hari, tanpa kartu kredit. lakustore.id', beats=[
        (0, Beat([(T(('Toko udah jadi.', 110, CHAR), ('Kok belum', 140, ORANGE), ('ada yang beli?', 130, ORANGE)), C, 860, None)], sfx=False)),
        (4.96, Beat([(T(('Coba 1 hal:', 100, GRAY, 'Medium'), ('pesan sendiri', 140, BLUE), ('dari HP kamu.', 110, CHAR)), C, 880, None)], bg=BTINT)),
        (8.32, Beat(items)),
        (11.84, Beat([(T(('Kamu bingung?', 120, CHAR), ('Pembeli juga.', 130, RED)), C, 740, None),
                      (T(('Benerin,', 110, BLUE), ('baru share.', 110, BLUE)), C, 1100, 15.04)])),
        (17.2, Beat([(phone_card('LakuStore', ['Gratis 14 hari'], BLUE), C, 860, None)], bg=BTINT)),
    ], end=end_soft('Tes order hari ini.', 'Simpan, kirim ke temen yang', 'baru buka toko sendiri.'))


SPECS = dict(d22=d22, d24=d24, d25=d25, d26=d26, d27=d27, d28=d28, d29=d29)
VO = dict(d22='vo4/L1.mp3', d24='vo4/L2.mp3', d25='vo4/L3.mp3', d26='vo4/L4.mp3', d27='vo4/L5.mp3', d28='vo4/L6.mp3', d29='vo4/L7.mp3')
