makanan = ["pizza", "ayam geprek", "tempe", "ketoprak", "donat"]
print(makanan[1])
print(makanan[4])
print(makanan[-2])

minuman = ["jus", "jamu", "susu"]
print(minuman[2])
minuman[2] = "kopi"
print(minuman[2])
print(minuman)

buah = ["pisang", "naga"]
print(buah)

# append() = untuk menambah nilai di akhir
buah.append("durian")
print(buah)

# remove() untuk menghapus nilai tertentu
buah.remove("naga")
print(buah)

#pop() untuk menghapus elemen terakhir
angka = [1, 2, 3, 4, 5]
angka.pop()
print(angka)

# del untuk menghapus berdasarkan index
del angka[2]
print(angka)

# insert untuk menambahkan nilai ke index tertentu
angka.insert(2, 14)
print(angka)

# len untuk menghitung panjang list
makanan = ["pizza", "ayam geprek", "tempe", "ketoprak", "donat"]
print(len(makanan))

# list bisa digabungkan
satu = [1, 2, 3, 4, 5]
print(satu)
dua = [6, 7, 8, 9, 10]
print(dua)
gabungan = satu + dua
print(gabungan)

# for loop di list
banyak_makanan = ["pizza", "ayam geprek", "tempe", "ketoprak", "donat"]
for makanan in banyak_makanan :
    print(makanan)

for i in range (0, len(banyak_makanan)) :
    print(banyak_makanan[i])

# mengecek apakah nilai ada di list
banyak_makanan = ["pizza", "ayam geprek", "tempe", "ketoprak", "donat"]
if "tahu" in banyak_makanan :
    print("Ada tahu")

else :
    print("Tidak ada")