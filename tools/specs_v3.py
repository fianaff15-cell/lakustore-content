"""Reels that replace the last feed posts (days 20, 22, 24, 25, 27, 29, 30), built 27 Dec 2026.
Same renderer as v2 (reels_v2.py). Beat times are ElevenLabs word start times (seconds, before tempo).
Voice: ElevenLabs "Nara - Clear, Professional", eleven_v4, one take each. Usage:
  python3 -c "import specs_v3, reels_v2; reels_v2.render(specs_v3.SPECS['d20'](), 'vo/d20.mp3', '../reels/d20.mp4')"
"""
from reels_v2 import Beat, text_img, badge, phone_card, W, RED, GREEN
from common import ORANGE, BLUE, CHAR, GRAY, OTINT, BTINT
from specs_v2 import T, end_soft, C


def d20():  # seller-life POV test 1
    return dict(tempo=1.08, beats=[
        (0, Beat([(T(('POV:', 110, GRAY), ('tutup buku', 150, CHAR), ('akhir bulan.', 150, ORANGE)), C, 860, None)], sfx=False)),
        (2.96, Beat([(T(('Omzet', 110, CHAR), ('kelihatan GEDE', 140, GREEN)), C, 720, None),
                     (T(('Saldo?', 140, RED)), C, 1060, 4.8),
                     (T(('Gitu-gitu aja.', 100, GRAY, 'Medium')), C, 1240, 5.6)])),
        (7.12, Beat([(T(('Potongan', 110, CHAR), ('tiap pesanan', 110, CHAR), ('nggak pernah', 120, RED), ('dihitung.', 120, RED)), C, 880, None)], bg=OTINT)),
        (10.72, Beat([(phone_card('Coba hari ini', ['1 produk terlaris', 'Hitung potongannya'], BLUE), C, 760, None),
                      (T(('Kaget nggak?', 140, ORANGE)), C, 1180, 12.96)])),
    ], end=end_soft('Hitung malam ini.', 'Kirim ke temen yang', 'lagi tutup buku.'))


def d22():
    return dict(tempo=1.08, beats=[
        (0, Beat([(T(('Marketplace', 140, ORANGE), ('aja, cukup?', 140, CHAR)), C, 860, None)], sfx=False)),
        (2.72, Beat([(phone_card('Marketplace', ['Biar dicari orang'], ORANGE), C, 860, None)])),
        (4.96, Beat([(phone_card('Sosmed', ['Bangun brand'], BLUE), C, 860, None)])),
        (6.88, Beat([(phone_card('Toko sendiri', ['Margin sehat', 'Pelanggan setia'], GREEN), C, 860, None)], bg=BTINT)),
        (9.92, Beat([(T(('Tiap channel', 110, CHAR), ('punya tugas.', 140, ORANGE)), C, 760, None),
                     (T(('Ukur tiap bulan.', 100, BLUE)), C, 1100, 11.76)])),
    ], end=end_soft('Simpan dulu.', 'Kirim ke temen yang', 'jualan di satu tempat aja.'))


def d24():
    steps = [('Hitung margin tiap channel', 4.48), ('Aktifkan toko sendiri', 6.56), ('Arahkan traffic sosmed', 8.4),
             ('Kumpulin data pelanggan', 10.64), ('Evaluasi tiap bulan', 12.8)]
    items = []
    for i, (s, t) in enumerate(steps):
        items.append((T(('\u2022 ' + s, 68, CHAR)), C, 520 + i * 170, None if i == 0 else t))
    return dict(tempo=1.08, beats=[
        (0, Beat([(T(('Resolusi', 130, CHAR), ('seller 2027', 150, ORANGE)), C, 800, None),
                  (T(('versi realistis.', 90, GRAY, 'Medium')), C, 1120, 2.72)], sfx=False)),
        (4.48, Beat(items)),
    ], end=end_soft('Simpan buat Januari.', 'Kirim ke partner bisnismu', 'buat dicek bareng.'))


def d25():  # seller-life POV test 2
    return dict(tempo=1.08, beats=[
        (0, Beat([(phone_card('Chat pelanggan setia', ['"Kak, ada toko', 'sendiri nggak?"'], BLUE), C, 860, None)], sfx=False)),
        (3.84, Beat([(T(('Kamu cuma bisa', 100, CHAR), ('kirim link', 110, CHAR), ('marketplace.', 130, RED)), C, 880, None)])),
        (6.48, Beat([(T(('Target 2027', 140, ORANGE), ('nggak usah muluk.', 100, CHAR)), C, 880, None)], bg=OTINT)),
        (9.56, Beat([(T(('Satu produk.', 110, CHAR)), C, 640, None),
                     (T(('Satu link.', 110, CHAR)), C, 860, 10.6),
                     (T(('Satu toko', 120, ORANGE), ('milikmu sendiri.', 110, ORANGE)), C, 1130, 11.48)])),
    ], end=end_soft('Mulai dari satu.', 'Kirim ke temen yang', 'pelanggannya sering nanya.'))


def d27():
    return dict(tempo=1.10, beats=[
        (0, Beat([(T(('Pembeli pertama.', 120, CHAR), ('Terus hilang.', 140, RED)), C, 860, None)], sfx=False)),
        (2.96, Beat([(T(('Repeat order =', 110, CHAR), ('margin paling', 120, GREEN), ('sehat.', 140, GREEN)), C, 880, None)], bg=BTINT)),
        (6.24, Beat([(phone_card('Kenali dia', ['Konten berguna,', 'bukan cuma promo'], BLUE), C, 860, None)])),
        (10.32, Beat([(phone_card('Kasih alasan balik', ['Voucher repeat order'], ORANGE), C, 760, None),
                      (phone_card('Lalu', ['Minta ulasannya'], GREEN), C, 1140, 14.0)])),
    ], end=end_soft('Mulai dari satu pembeli.', 'Kirim ke temen yang', 'pembelinya jarang balik.'))


def d29():
    days = [('Hari 1-2', 'Produk, foto, deskripsi', 3.36), ('Hari 3', 'Harga dan ongkir', 7.52), ('Hari 4', 'Pembayaran, tes order', 10.0),
            ('Hari 5-6', 'Umumin di sosmed', 13.0), ('Hari 7', 'Launch, ganti link bio', 15.92)]
    items = []
    for i, (d, s, t) in enumerate(days):
        items.append((T((d, 64, ORANGE), (s, 76, CHAR)), C, 470 + i * 205, None if i == 0 else t))
    return dict(tempo=1.12, beats=[
        (0, Beat([(T(('Toko sendiri', 140, CHAR), ('dalam 7 hari.', 140, ORANGE)), C, 800, None),
                  (T(('Bisa?', 120, BLUE)), C, 1130, 2.32)], sfx=False)),
        (3.36, Beat(items)),
    ], end=end_soft('Simpan checklist-nya.', 'Kirim ke temen yang', 'mau buka toko sendiri.'))


def d30():
    end = Beat([(T(('Siap punya', 90, CHAR), ('channel sendiri?', 110, ORANGE)), C, 720, 0),
                (T(('Hubungi kami di', 64, CHAR, 'Medium')), C, 1000, 0.25),
                (T(('lakustore.id', 120, BLUE)), C, 1130, 0.35),
                (T(('(link di bio)', 50, GRAY, 'Medium')), C, 1260, 0.5)])
    return dict(tempo=1.06, beats=[
        (0, Beat([(T(('30 hari', 170, ORANGE), ('bongkar biaya', 110, CHAR), ('marketplace.', 110, CHAR)), C, 860, None)], sfx=False)),
        (3.28, Beat([(T(('Tinggal satu', 110, CHAR), ('pertanyaan:', 110, CHAR)), C, 700, None),
                     (T(('kapan punya', 110, ORANGE), ('channel sendiri?', 120, ORANGE)), C, 1060, 5.72)])),
        (7.76, Beat([(phone_card('LakuStore', ['Kurir', 'Resi', 'Pembayaran'], BLUE), C, 760, None),
                     (badge('check', 120), C, 1180, 10.48)], bg=BTINT)),
        (11.6, Beat([(T(('Mulai di', 100, CHAR), ('lakustore.id', 150, BLUE)), C, 880, None)])),
    ], end=end)


SPECS = dict(d20=d20, d22=d22, d24=d24, d25=d25, d27=d27, d29=d29, d30=d30)
