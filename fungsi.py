def hitung_fungsi(x):
    if x == 0:
        return "Perhitungan gagal: x tidak boleh nol karena menyebabkan pembagian tak terdefinisi."
    return 2 * (x ** 3) + 2 * x + (15 / x)

x = int(input("Masukkan nilai X : \n"))

hasil = hitung_fungsi(x)

if isinstance(hasil, float):
    print(f"nilai dari f(x) = {x} pada persamaan 2x^3 + 2x + 15/x adalah:\n {hasil}")
else:
    print(hasil)
