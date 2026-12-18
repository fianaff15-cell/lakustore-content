from reels import *

def build(day):
    S = {}
    CT = 'Isi form kontak di lakustore.id'
    if day == 'd12':
        return dict(scenes=[
            hero(0.0, 3.05, [('Mitos:', 'O', 96), ('toko sendiri itu ribet', 'C', 72)]),
            list_scene(3.3, 8.45, 'Katanya...', [('x', 'Urus kurir sendiri', 3.4), ('x', 'Input resi satu per satu', 4.6), ('x', 'Pusing soal pembayaran', 5.95)]),
            list_scene(8.5, 14.6, 'Faktanya', [('check', 'Kurir terhubung', 8.9), ('check', 'Sistem resi terhubung', 10.4), ('check', 'Payment gateway terhubung', 11.9)]),
            flow_scene(14.85, 20.5, [('card', 'Bayar', 'payment gateway', 14.9, False), ('truck', 'Kirim', 'kurir terhubung', 16.4, False), ('receipt', 'Resi', 'langsung tersedia', 18.1, True)]),
            cta_scene(20.9, 'Kamu fokus jualan', 21.0, 21.4)])
    if day == 'd15':
        return dict(scenes=[
            hero(0.0, 5.0, [('Ongkir dan resi', 'O', 80), ('PR terbesar jualan', 'C', 66), ('di luar marketplace', 'C', 66)]),
            flow_scene(5.1, 11.3, [('store', 'Toko kamu', None, 5.1, False), ('truck', 'Agregator 3PL', 'milik LakuStore', 6.6, False), ('truck', 'Kurir', 'terhubung', 8.2, True)]),
            flow_scene(11.4, 14.0, [('tag', 'Pesanan masuk', None, 11.4, False), ('receipt', 'Resi tersedia', 'terintegrasi', 12.4, True)]),
            cta_scene(14.0, 'Tanpa input manual satu per satu', 14.2, 14.85)])
    if day == 'd18':
        return dict(foot=('Angka ilustrasi, bukan tarif platform tertentu', 0.0, 18.3), scenes=[
            hero(0.0, 2.0, [('Simulasi', 'O', 92), ('sederhana', 'C', 92)]),
            calc_scene(2.0, 9.5, [('Potongan per pesanan', 'Rp16.250', 2.0), ('x Pesanan per bulan', '1.000', 4.9)]),
            number_scene(9.4, 13.6, 'potongan per bulan', 16250000, 9.9, 9.45, 12.6),
            flow_scene(13.7, 18.3, [('tag', 'Voucher pelanggan', 'sebagian', 13.7, False), ('chart', 'Margin', 'sebagian', 15.4, True)]),
            cta_scene(18.4, 'Hitung dengan angka tokomu sendiri', 18.8, 19.35)])
    if day == 'd19':
        return dict(scenes=[
            hero(0.0, 4.4, [('Jangan hanya lihat omzet.', 'C', 48), ('Hitung margin bersih', 'O', 58), ('per channel.', 'O', 92)]),
            table_scene(4.3, 11.4, 'Harga jual', [('Komisi', 5.35), ('Biaya proses', 6.3), ('Biaya logistik', 7.2), ('Promo dan iklan', 8.2), ('Modal produk', 8.95)], 4.4),
            hero(11.4, 12.45, [('Sisanya =', 'C', 64), ('untung bersihmu', 'B', 64)]),
            hero(12.5, 15.0, [('Hitung untuk', 'C', 68), ('setiap channel', 'O', 68)]),
            cta_scene(15.0, 'Channel mana yang paling menguntungkan?', 15.2, 15.7)])
    if day == 'd21':
        return dict(foot=('Ringkasan dari pemberitaan, bukan nasihat hukum', 0.0, 20.9), scenes=[
            hero(0.0, 7.0, [('8 Juni 2026', 'O', 80), ('Permendag 19/2026', 'C', 64), ('transparansi biaya', 'B', 64)]),
            list_scene(7.0, 13.5, 'Kabar baik untuk seller', [('check', 'Biaya wajib transparan', 7.4), ('check', 'Perubahan biaya perlu persetujuan penjual', 9.85)]),
            hero(13.5, 17.5, [('Satu channel', 'C', 76), ('tetap berisiko', 'O', 76)]),
            list_scene(17.5, 20.9, 'Toko sendiri: kamu yang atur', [('check', 'Harga', 17.85), ('check', 'Promo', 18.4), ('check', 'Hubungan dengan pelanggan', 19.8)]),
            cta_scene(21.0, 'Kendali ada di tanganmu', 21.2, 21.45)])
    if day == 'd23':
        return dict(scenes=[
            hero(0.0, 2.4, [('Akhir tahun,', 'C', 84), ('saatnya audit.', 'O', 84)]),
            list_scene(2.4, 11.4, 'Langkah audit', [('1', 'Buka laporan penjualan 2026', 2.7), ('2', 'Jumlahkan semua potongan platform', 5.25), ('3', 'Komisi, biaya proses, logistik, promo', 7.4)]),
            hero(11.4, 14.6, [('Bayangkan angka itu', 'C', 56), ('kembali ke bisnismu', 'O', 56)]),
            list_scene(14.5, 22.1, 'Ruang untuk 2027', [('check', 'Stok baru', 14.95), ('check', 'Diskon pelanggan', 17.4), ('check', 'Margin lebih sehat', 18.9)]),
            cta_scene(22.35, 'Mulai 2027 dengan channel sendiri', 22.6, 22.95)])
    if day == 'd26':
        return dict(scenes=[
            hero(0.0, 1.4, [('Siapa', 'C', 88), ('pelangganmu?', 'O', 88)]),
            compare_scene(1.3, 11.4, [
                ('Marketplace', ORANGE, 'x', ['Data pembeli dikelola platform', 'Sulit membangun hubungan langsung'], 1.3),
                ('Toko sendiri', BLUE, 'check', ['Pelanggan ada di tanganmu', 'Riwayat pesanan ada di tanganmu'], 2.0)], 7.0),
            cta_scene(11.4, 'Kenali mereka. Buat mereka kembali.', 11.8, 12.4)])
    if day == 'd28':
        return dict(scenes=[
            hero(0.0, 3.5, [('3 kesalahan seller', 'O', 70), ('saat buka toko sendiri', 'C', 58)]),
            list_scene(3.4, 12.8, 'Hindari ini', [('x', 'Langsung tinggalkan marketplace', 3.9), ('x', 'Traffic sosmed tidak diarahkan ke toko', 6.25), ('x', 'Margin per channel tidak dihitung', 8.85)]),
            list_scene(12.9, 18.4, 'Solusinya', [('check', 'Marketplace: jangkauan', 13.35), ('check', 'Toko sendiri: margin dan pelanggan setia', 15.3)]),
            cta_scene(18.5, 'Gabungkan channel dengan cerdas', 18.9, 19.4)])

if __name__ == '__main__':
    day = sys.argv[1]
    src = f'/tmp/repo/lakustore-content/reels/{day}.mp4'
    maxt = float(sys.argv[3]) if len(sys.argv) > 3 else None
    out = sys.argv[2]
    render(day, build(day), src, out, max_t=maxt)
    print('done', out)
