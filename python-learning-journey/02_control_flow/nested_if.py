minuman = input("Pilih minuman (Kopi / Teh) : ")
suhu = input("Pilih suhu (Panas / Dingin) : ")

if minuman == "Kopi" :
    if suhu == "Pamas" :
        print("Kamu memilih kopi panas, mantap untuk begadang!")
    else : 
        if suhu == "Dingin" :
            print("Kopi dingin, cocok diminum siang hari!")


elif minuman == "Teh" :
    if suhu == "Panas" : 
        print("Teh panas, enak diminum sore hari.")
    else : 
        if suhu == "Dingin" :
            print("Teh dingin, segar dan menyenangkan!")

else :
    print("Jenis minuman tidak dikenali.")
