# Operasi_Matriks.py

import numpy as np

# Matriks A dan B 
A = np.array([[2, 3],[4, 5],[6, 7]])

B = np.array([[1, 2],[3, 4],[5, 6]])


# Penjumlahan Matriks

if A.shape == B.shape:
    hasil_tambah = np.add(A, B)
else:
    hasil_tambah = "Ukuran matriks tidak sama, tidak bisa dijumlahkan."


# pengurangan Matriks

if A.shape == B.shape:
    hasil_kurang = np.subtract(A, B)
else:
    hasil_kurang = "Ukuran matriks tidak sama, tidak bisa dikurangkan."



# Perkalian Matriks
 
# untuk perkalian, B harus berukuran 2x3 agar sesuai syarat kolom A == baris B 
B_kali = np.array([[1, 2, 3],[4, 5, 6]])

if A.shape[1] == B_kali.shape[0]:
   hasil_kali = np.dot(A, B_kali)
else:
    hasil_kali ="Tidak bisa dikalikan karena ukuran tidak sesuai."


# TAMPILKAN HASILNYA

print("Matriks A:")
print(A)

print("\nMatriks B:")
print(B)

print("\nHasil Pwnjumlahan (A + B):")
print(hasil_tambah)

print("\nHasil Pengurangan (A - B):")
print(hasil_kurang)

print("\nMatriks B untuk perkalian:")
print(B_kali)

print("\nHasil Perkalian (A x B):")
print(hasil_kali)

