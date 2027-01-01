def tampilkan_film():
    print("\n1. AVENGERS DOOMSDAY")
    print("2. DUNE PART THREE")
    print("3. 3726 MDPL")
    print("4. THE ODDYSEY")
    print("5. FILOSOFI TERAS")

def tampilkan_jam():
    print("\n1. 10.30")
    print("2. 12.30")
    print("3. 15.00")
    print("4. 19.00")

def jenis_tiket():
    print("1. Reguler 2D")
    print("2. IMAX")

def harga_tiket(tiket, film):
    harga_dasar = 0
    if film == 1:
        harga_dasar = 50000
    elif film == 2:
        harga_dasar = 45000
    elif film == 3:
        harga_dasar == 45000
    elif film == 4:
        harga_dasar = 40000
    elif film == 5:
        harga_dasar = 40000
    else :
        print("Tidak valid")
        return 0

    if tiket == 1:
        return harga_dasar
    elif tiket == 2:
        return harga_dasar * 1.5
    else :
        print("Jenis tiket tidak valid")
        return 0
    
def main():
    status = input("Status bioskop (buka/tutup) : ")

    if status.lower() == "buka":
        print("=== Selamat Datang di XXI ===")
        print("=============================")
    elif status.lower() == "tutup":
        print("Bioskop tutup.")
        return 
    else :
        print("Input tidak valid")
        return 

    jenis_tiket()
    tiket = int(input("Pilih jenis tiket (1/2): "))
    if tiket < 1 or tiket > 2:
        print("Jenis tiket tidak valid.")

    tampilkan_film()
    film = int(input("Pilih film (1-5): "))
    if film < 1 or film > 5:
            print("Jenis tiket tidak valid.")

    tampilkan_jam()
    jam = int(input("Pilih jam (1-4): "))
    if jam < 1 or jam > 4:
            print("Jenis tiket tidak valid.")

    jumlah_tiket = int(input("Masukkan jumlah tiket : "))
    total_biaya = harga_tiket(tiket, film) * jumlah_tiket

    print("============================")
    print(f"Total tiket : {jumlah_tiket}")
    print(f"Total harga : {total_biaya}")

main()