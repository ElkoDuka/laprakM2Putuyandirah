tinggi = float(input("Masukkan tinggi badan (m): "))
bmi_diharapkan = float(input("Masukkan BMI yang diinginkan: "))

berat_diperlukan = bmi_diharapkan * (tinggi ** 2)

print(f"Berat badan yang diperlukan adalah {berat_diperlukan:.2f} kg")
