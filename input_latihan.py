print('\n======= JASA CUCI MOBIL DAN MOTOR =======')

# Harga Jasa Cuci Motor dan Mobil
harga_cuci_motor = 12000
harga_cuci_mobil = 36000

# Daftar Harga Cuci Motor dan Mobil
print("| Harga Cuci Motor", f"Rp. {harga_cuci_motor:,}".replace(",", "."))
print("| Harga Cuci Mobil", f"Rp. {harga_cuci_mobil:,}".replace(",", "."))

print('-----------------------------------------')

# Jumlah Unit Motor dan Mobil
jumlah_unit_motor = int(input('| Masukkan Unit Motor : '))
jumlah_unit_mobil = int(input('| Masukkan Unit Mobil : '))

print('=========================================')

# Pendapatan Harian
pendapatan_harian_motor = harga_cuci_motor * jumlah_unit_motor
pendapatan_harian_mobil = harga_cuci_mobil * jumlah_unit_mobil

hasil_pendapatan_harian_motor = f"{pendapatan_harian_motor:,}".replace(",", ".")
hasil_pendapatan_harian_mobil = f"{pendapatan_harian_mobil:,}".replace(",", ".")

# Biaya Operasional 25%
biaya_operasi_motor = pendapatan_harian_motor * 0.25
biaya_operasi_mobil = pendapatan_harian_mobil * 0.25

hasil_biaya_operasi_motor = f"{biaya_operasi_motor:,.0f}".replace(",", ".")
hasil_biaya_operasi_mobil = f"{biaya_operasi_mobil:,.0f}".replace(",", ".")

# Pendapatan Bersih
pendapatan_bersih_motor = pendapatan_harian_motor - biaya_operasi_motor
pendapatan_bersih_mobil = pendapatan_harian_mobil - biaya_operasi_mobil

hasil_pendapatan_bersih_motor = f"{pendapatan_bersih_motor:,.0f}".replace(",", ".")
hasil_pendapatan_bersih_mobil = f"{pendapatan_bersih_mobil:,.0f}".replace(",", ".")

# =================================================================================== #
print('| Pendapatan Harian Cuci Motor adalah', f"Rp. {hasil_pendapatan_harian_motor}")
print('| Pendapatan Harian Cuci Mobil adalah', f"Rp. {hasil_pendapatan_harian_mobil}")

print('=========================================')

print('| Biaya Operasional Harian Cuci Motor adalah', f"Rp. {hasil_biaya_operasi_motor}")
print('| Biaya Operasional Harian Cuci Mobil adalah', f"Rp. {hasil_biaya_operasi_mobil}")

print('=========================================')

print('| Pendapatan Bersih Cuci Motor adalah', f"Rp. {hasil_pendapatan_bersih_motor}")
print('| Pendapatan Bersih Cuci Mobil adalah', f"Rp. {hasil_pendapatan_bersih_mobil}\n")