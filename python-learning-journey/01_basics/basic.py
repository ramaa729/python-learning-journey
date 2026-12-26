# ini komentar

# membuat variabel seperti memberi label pada kotak
nama = "Budi"  # kotak bernama 'nama' berisi teks/tulisan budi
umur = 18      # kotak bernama 'umur' berisi angka 18
tinggi = 170.85   # kotak bernama 'tinggi' berisi angka 170

print(type (nama))
print(type(tinggi))
print(type(umur))

print("Nama saya", nama, ", umur saya", umur, ", tinggi saya", tinggi )

nilai = 80
print(nilai)
nilai = 90
print(nilai)

print(nama, umur, tinggi)

panjang = 5
lebar = 6
luas = panjang * lebar
print("Luas : ", luas)

#nama = input("Masukkan nama anda: ")
#print("Halo ", nama)

#umur_teks = input("Masukkan umur anda: ")
#umur = int(umur_teks)
#print("Umur : ", umur)
#print("Tipe data : ", type(umur))

# manipulasi string
nama = "budi"
umur = 18
pesan = "Nama saya " + nama + " dan umur saya " + str(umur)
print(pesan)

print(len(nama))
print(len(pesan))

nama = "Python"
print(nama[0])
print(nama[5])
#print(nama[6]) #error karena index ke 6 itu ga ada
print(nama[-2])

nama = "PADJADJARAN"
print(nama[1 : 6])
print(nama[ : 5])
print(nama[ 8 : ])
print(nama[ : ])

kata = " pramuda "
kata_upper = kata.upper()
print(kata_upper)

kata_lower = kata.lower()
print(kata_lower)

kata_title = kata.title()
print(kata_title)

kata_kapital = kata.capitalize()
print(kata_kapital)

kata_strip = kata.strip()
print(kata_strip)

kata_ganti = kata.replace("pramuda", "pratua")
print(kata_ganti)

kata_itung = kata.count("p")
print(kata_itung)

kata_cari = kata.find("muda")
print(kata_cari)
