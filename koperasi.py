#Menginput 3 setoran mingguan
setoran1 = int (input ("Masukkan setoran1: "))
setoran2 = int (input ("Masukkan setoran2: "))
setoran3 = int (input ("Masukkan setoran3: "))


if setoran1 <= 0 or setoran2 <= 0 or setoran3 <=0:  # memeriksa jika inputan tidak valid
    print("Inputan tidak valid")
    
    
else:
#menjumlahkan semua setoran
    jumlah = setoran1 + setoran2 + setoran3
    print(f"jumlah setoran : Rp {jumlah}")

if jumlah <300000: #jika jumlah lebih kecil dari 300000
    print("jumlah rendah")
elif jumlah <= 600000: #jika jumlah 300000 sampai 600000
    print("jumlah sedang")
else: #>=600000
    print("jumlah tinggi")
    
    
