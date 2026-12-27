def nama_function() :
    # kode yg akan dijalankan
    print("halo budi")
    
# memanggil function
nama_function()
nama_function()
nama_function()

# function dengan parameter
def sapa_nama(nama) :
    print("Halo", nama)
    print("Senang berkenalan dengan anda")

sapa_nama("joko")

def hitung_luas_segitiga(alas, tinggi) :
    luas = (alas * tinggi) / 2
    print("Luas segitga dengan alas", alas, "dan tinggi", tinggi, "adalah", luas)

hitung_luas_segitiga(5, 4)

# function dengan return value
def hitung_luas_lingkaran(r) :
    pi = 3.14
    luas = pi * r * r
    return luas

luas1 = hitung_luas_lingkaran(7)
luas2 = hitung_luas_lingkaran(14)

print("Luas lingkaran dengan jari - jari 7 adalah", luas1)
print("Luas lingkaran dengan jari - jari 14 adalah", luas2)
print("TOtal luas = ", luas1 + luas2)

# function dengan default parameter
def sapa(nama, sapaan = "Halo") :
    print(sapaan, nama)

sapa("Budi")
sapa("Eno", "hay")

# function dengan keyword argument
def perkenalan (nama, umur, kota) :
    print("Nama : ", nama)
    print("Umur : ", umur)
    print("Asal : ", kota)
    print("-----")

perkenalan("Rama", 18, "Tangsel") # positional arguments (urutan argument harus sesuai)
perkenalan(kota = "Tangsel", umur = 18, nama = "Rama") # keyword arguments (urutan argument bebas)

def buat_profil (nama, umur, kota = "Bandung", pekerjaan = "Masih nganggur") :
    print(f"=== PROFIL {nama.upper()} ===")
    print(f"Umur      : {umur} tahun")
    print(f"Asal kota : {kota}")
    print(f"Pekerjaan : {pekerjaan}")
    print("============================")

# positional + keyword arguments
buat_profil("Alice", 25) #default
buat_profil("Budi", 18, pekerjaan = "Atlet Voli")
buat_profil("Joko", 30, kota = "Surabaya")
buat_profil("Meqi", 14, kota = "Papua", pekerjaan = "Gamer")


# local variable
def fungsi_test() :
    x = 10
    print("Nilai x adalah", x)

x = 15
fungsi_test()
print("Nilai x adalah ", x)

# global variable
nama_global = "Cahyo"

def cetak_nama() :
    print("Nama :", nama_global) # bisa mengakses global variable

def ubah_nama() :
    global nama_global
    print("Nama local : ", nama_global)
    nama_global = "Jawir" # mengubah global variable

cetak_nama() # outputya adalah cahyo
ubah_nama() # global variable nya diubah dari cahyo jadi jawir
cetak_nama() # outputnya adalah jawir



# parameter dinamis
# * untuk list
# ** untuk dictionary
def cetak_list (*list) :
    for item in list :
        print(item)

cetak_list(1, 2, 3, 4, 5)

def cetak_dictionary (**dictionary) :
    for key, value in dictionary.items() :
        print(f"{key} : {value}")

cetak_dictionary(Nama = "Badar", Kota = "Malang", Universitas = "UB")

