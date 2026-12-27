# 1 desember 2025

#age = int(input("Masukkan umur anda : "))
#if age >= 18 :
    #print("Remaja")


"""Soal 1 — Percabangan (if - else)
Buat program yang meminta pengguna memasukkan sebuah angka.
Program harus menampilkan apakah angka tersebut positif, negatif, atau nol.
angka = int(input("Input angka : "))
if angka > 0 :
    print("Angka positif")

elif angka < 0 :
    print("Angka negatif")

else : 
    print("Angka nol")"""

""" Soal 2 — Perulangan dan List
Buat program yang:
Meminta pengguna memasukkan 5 angka dan menyimpannya ke dalam list.
Menampilkan angka terbesar dan angka terkecil dari list tersebut."""

angka_list = []

print("Masukkan 5 angka : ")

for i in range(5) :
    nilai = int(input(f"Angka ke - {i + 1} : "))
    angka_list.append(nilai)

terbesar = max(angka_list)
terkecil = min(angka_list)

print("Angka terbesar di dalam list : ", terbesar)
print("Angka terkecil di dalam list : ", terkecil)

"""def hitung_luas_persegi(sisi) :
    return  sisi * sisi
    
sisi = int(input("Masukkan panjang sisi : "))
luas = hitung_luas_persegi(sisi)

print("Luas persegi adalah : ", luas)"""