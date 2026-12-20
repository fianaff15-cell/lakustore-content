"""Fast-cut Reel specs (v2). Beat times are ElevenLabs word start times (seconds, before tempo)."""
from reels_v2 import Beat, text_img, badge, phone_card, W, RED, GREEN
from common import ORANGE, BLUE, CHAR, GRAY, OTINT, BTINT

C = W // 2

def T(*lines):
    out = []
    for ln in lines:
        txt, size, col = ln[:3]
        out.append((txt, size, col, ln[3] if len(ln) > 3 else 'Bold'))
    return text_img(out)

def end_soft(a, b1, b2):
    return Beat([(T((a, 96, ORANGE)), C, 760, 0),
                 (T((b1, 62, CHAR, 'Medium'), (b2, 62, CHAR, 'Medium')), C, 1000, 0.25),
                 (T(('lakustore.id', 52, BLUE)), C, 1320, 0.5)])

def d15():
    return dict(tempo=1.06, beats=[
        (0, Beat([(T(('Order masuk dari IG.', 84, CHAR), ('Kirimnya', 150, ORANGE), ('gimana?', 150, ORANGE)), C, 860, None)], sfx=False)),
        (4.147, Beat([(badge('x', 120), C, 600, None), (T(('Bandingin ongkir', 104, CHAR), ('satu-satu', 120, RED)), C, 860, None)])),
        (6.64, Beat([(phone_card('Agregator 3PL LakuStore', ['Kurir dipilihin'], BLUE), C, 700, None),
                     (phone_card('Resi otomatis', ['Resi langsung jadi'], GREEN), C, 1080, 9.6)])),
        (11.187, Beat([(T(('Kamu?', 150, BLUE)), C, 640, None),
                       (T(('Tinggal', 96, CHAR), ('tempel label.', 140, ORANGE)), C, 960, 11.893)])),
    ], end=end_soft('Simpan dulu.', 'Kirim ke temen yang masih', 'pusing ngirim paket.'))

def d18():
    return dict(tempo=1.08, foot='Angka ilustrasi, bukan tarif platform tertentu', beats=[
        (0, Beat([(T(('Rp16 JUTA', 170, ORANGE), ('sebulan.', 110, CHAR), ('Ke mana?', 110, CHAR)), C, 860, None)], sfx=False)),
        (1.28, Beat([(T(('Potongan', 90, GRAY, 'Medium'), ('Rp16.250', 170, CHAR), ('per pesanan', 90, CHAR)), C, 860, None)])),
        (3.6, Beat([(T(('Kecil, kan?', 150, BLUE)), C, 880, None)], bg=BTINT)),
        (4.72, Beat([(T(('x 1.000', 190, CHAR), ('pesanan / bulan', 90, GRAY, 'Medium')), C, 880, None)])),
        (7.097, Beat([(T(('=', 120, CHAR), ('Rp16.250.000', 130, ORANGE), ('TIAP BULAN', 100, RED)), C, 880, None)], bg=OTINT)),
        (9.84, Beat([(T(('Bayangin...', 90, GRAY, 'Medium')), C, 470, None),
                     (phone_card('Separuh', ['Voucher pelanggan'], BLUE), C, 760, 10.88),
                     (phone_card('Separuh', ['Balik ke kantongmu'], ORANGE), C, 1130, 13.36)])),
    ], end=end_soft('Hitung pakai angka tokomu.', 'Kirim ke partner bisnismu', 'yang pegang keuangan.'))

def d19():
    rows = [('Komisi', 7.84), ('Biaya proses', 8.88), ('Ongkir', 10.0), ('Promo', 10.8), ('Iklan', 11.32), ('Modal', 12.08)]
    items = [(T(('Harga jual', 100, CHAR)), C, 470, None)]
    for i, (r, t) in enumerate(rows):
        items.append((T(('- ' + r, 84, RED)), C, 610 + i * 125, t))
    return dict(tempo=1.10, beats=[
        (0, Beat([(T(('Omzet naik.', 140, CHAR), ('Untung turun?', 140, RED)), C, 860, None)], sfx=False)),
        (3.827, Beat([(T(('Yang kamu lihat:', 70, GRAY, 'Medium'), ('OMZET', 170, CHAR)), C, 760, None),
                      (T(('bukan margin.', 110, ORANGE)), C, 1080, 5.6)])),
        (6.88, Beat(items)),
        (12.693, Beat([(T(('Sisanya =', 100, CHAR), ('UNTUNGMU', 170, GREEN)), C, 880, None)])),
        (14.8, Beat([(T(('Hitung', 110, CHAR), ('per channel.', 120, CHAR)), C, 760, None),
                     (T(('Kaget nggak?', 130, ORANGE)), C, 1100, 16.12)])),
    ], end=end_soft('Simpan rumusnya.', 'Kirim ke temen yang', 'cuma lihat omzet.'))

def d21():
    return dict(tempo=1.10, foot='Ringkasan dari pemberitaan, bukan nasihat hukum', beats=[
        (0, Beat([(T(('Aturan baru', 140, CHAR), ('buat seller.', 140, ORANGE)), C, 800, None),
                  (T(('Udah tahu?', 84, GRAY, 'Medium')), C, 1130, 1.92)], sfx=False)),
        (2.88, Beat([(T(('8 Juni 2026', 140, BLUE), ('Permendag 19/2026', 84, CHAR)), C, 860, None)])),
        (4.8, Beat([(badge('check', 120), C, 600, None), (T(('Biaya wajib', 110, CHAR), ('transparan', 130, GREEN)), C, 870, None)])),
        (7.52, Beat([(badge('check', 120), C, 580, None), (T(('Perubahan biaya', 100, CHAR), ('perlu persetujuan', 90, GREEN), ('penjual', 110, GREEN)), C, 900, None)])),
        (10.624, Beat([(T(('Kabar baik.', 160, GREEN)), C, 880, None)], bg=BTINT)),
        (11.904, Beat([(T(('Tapi aturannya', 104, CHAR), ('tetap bukan', 104, CHAR), ('kamu yang bikin.', 110, RED)), C, 880, None)])),
        (15.107, Beat([(T(('Di toko sendiri:', 90, CHAR)), C, 520, None),
                       (phone_card('Harga', ['Kamu yang tentukan'], BLUE), C, 790, 16.16),
                       (phone_card('Promo', ['Kamu yang atur'], ORANGE), C, 1150, 16.64)])),
    ], end=end_soft('Simpan dulu.', 'Kirim ke grup seller kamu,', 'biar nggak ketinggalan.'))

def d23():
    return dict(tempo=1.10, beats=[
        (0, Beat([(T(('Tahun ini kamu', 100, CHAR), ('bayar berapa ke', 100, CHAR), ('marketplace?', 140, ORANGE)), C, 860, None)], sfx=False)),
        (3.36, Beat([(T(('Total potongan', 100, CHAR), ('2026', 200, ORANGE), ('= Rp ???', 120, RED)), C, 880, None)])),
        (7.6, Beat([(phone_card('Audit 2026', ['Buka laporan'], BLUE), C, 560, None),
                    (phone_card('Jumlahin', ['Komisi + biaya proses'], ORANGE), C, 910, 8.64),
                    (phone_card('Tambah', ['Ongkir + promo'], ORANGE), C, 1260, 11.12)])),
        (12.56, Beat([(T(('Udah?', 190, BLUE)), C, 880, None)], bg=BTINT)),
        (13.344, Beat([(T(('Bayangin angka itu', 90, CHAR), ('balik ke bisnismu', 110, ORANGE), ('di 2027.', 140, ORANGE)), C, 880, None)])),
    ], end=end_soft('Audit malam ini.', 'Kirim ke partner bisnismu', 'sebelum tutup tahun.'))

def d26():
    return dict(tempo=1.06, beats=[
        (0, Beat([(T(('Pelanggan setiamu', 112, CHAR), ('namanya', 140, ORANGE), ('siapa?', 140, ORANGE)), C, 860, None)], sfx=False)),
        (1.28, Beat([(phone_card('Pelanggan paling setia', ['Nama: ???', 'No. HP: ???'], BLUE), C, 860, None)])),
        (5.84, Beat([(T(('Di marketplace,', 100, CHAR), ('datanya', 120, CHAR), ('bukan punyamu.', 120, RED)), C, 880, None)])),
        (9.488, Beat([(T(('Di toko sendiri:', 90, CHAR)), C, 520, None),
                      (phone_card('Pelanggan paling setia', ['Riwayat 7x order', 'Bisa dihubungi langsung'], GREEN), C, 830, 10.6),
                      (T(('Ajak mereka balik.', 100, ORANGE)), C, 1260, 11.92)])),
    ], end=end_soft('Kenali pelangganmu.', 'Kirim ke temen yang semua', 'pelanggannya di marketplace.'))

def d28():
    end = Beat([(T(('Mau siapin', 90, CHAR), ('toko sendiri?', 110, ORANGE)), C, 720, 0),
                (T(('Isi form kontak di', 64, CHAR, 'Medium')), C, 1000, 0.25),
                (T(('lakustore.id', 120, BLUE)), C, 1130, 0.35),
                (T(('(link di bio)', 50, GRAY, 'Medium')), C, 1260, 0.5)])
    return dict(tempo=1.10, beats=[
        (0, Beat([(T(('Jangan buka', 130, CHAR), ('toko sendiri', 130, ORANGE)), C, 800, None),
                  (T(('sebelum nonton ini.', 80, GRAY, 'Medium')), C, 1110, 1.28)], sfx=False)),
        (2.56, Beat([(T(('3 kesalahan', 160, RED), ('seller', 120, CHAR)), C, 880, None)])),
        (4.16, Beat([(badge('x', 120), C, 580, None), (T(('1. Langsung tinggalin', 84, CHAR), ('marketplace', 120, RED)), C, 860, None),
                     (T(('Jangan.', 96, GRAY)), C, 1160, 6.64)])),
        (7.76, Beat([(badge('x', 120), C, 580, None), (T(('2. Link di bio masih', 84, CHAR), ('ke marketplace', 110, RED)), C, 860, None)])),
        (11.56, Beat([(badge('x', 120), C, 580, None), (T(('3. Nggak hitung', 96, CHAR), ('margin per channel', 88, RED)), C, 860, None)])),
        (14.32, Beat([(T(('Hindari tiga ini,', 100, CHAR), ('baru jalan.', 150, ORANGE)), C, 880, None)])),
    ], end=end)

SPECS = dict(d15=d15, d18=d18, d19=d19, d21=d21, d23=d23, d26=d26, d28=d28)
