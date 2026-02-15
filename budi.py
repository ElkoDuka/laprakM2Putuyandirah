def hitung_keuangan(gaji_per_jam, jam_per_minggu):
    minggu_kerja = 5
    pendapatan_kotor = gaji_per_jam * jam_per_minggu * minggu_kerja
    pajak = 0.14 * pendapatan_kotor
    pendapatan_bersih = pendapatan_kotor - pajak

    pakaian_aksesori = 0.10 * pendapatan_bersih
    alat_tulis = 0.01 * pendapatan_bersih
    sisa_uang = pendapatan_bersih - (pakaian_aksesori + alat_tulis)

    sedekah = 0.25 * sisa_uang
    anak_yatim = 0.30 * sedekah
    kaum_dhuafa = sedekah - anak_yatim

    return (pendapatan_kotor, pendapatan_bersih, pakaian_aksesori, alat_tulis, sedekah, anak_yatim, kaum_dhuafa)

gaji_per_jam = float(input("Masukkan gaji per jam: "))
jam_per_minggu = float(input("Masukkan jumlah jam kerja per minggu: "))

hasil = hitung_keuangan(gaji_per_jam, jam_per_minggu)

print(f"Pendapatan sebelum pajak: Rp{hasil[0]:.2f}")
print(f"Pendapatan setelah pajak: Rp{hasil[1]:.2f}")
print(f"Uang untuk pakaian dan aksesoris: Rp{hasil[2]:.2f}")
print(f"Uang untuk alat tulis: Rp{hasil[3]:.2f}")
print(f"Uang yang disedekahkan: Rp{hasil[4]:.2f}")
print(f"Uang untuk anak yatim: Rp{hasil[5]:.2f}")
print(f"Uang untuk kaum dhuafa: Rp{hasil[6]:.2f}")
