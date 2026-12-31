# tuple mirip dengan list tapi tuple tidak bisa diotak atik / diubah

tanggal_lahir = (17, 9, 2007) # tanggal, bulan, tahun
print("Tanggal lahir = ", tanggal_lahir)

for i in tanggal_lahir :
    print(i)

# iterasi di tuple
for i in tanggal_lahir :
    print(tanggal_lahir)

# iterasi di tuple dengan index
for i in range (len(tanggal_lahir)) :
    print(tanggal_lahir[i])

# mau iterasi tanpa index maupun dengan index output nya sama aja