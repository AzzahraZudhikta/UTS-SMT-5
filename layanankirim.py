def hitung_ongkir(berat_kg, kota, asuransi=False):  # menghitung ongkos kirim
    tarif_dasar = {   
        "solo": 10000,
        "sragen": 15000,
        "boyolali": 20000,
        "semarang": 25000
    }  

    hasil = tarif_dasar[kota] + 2000 * berat_kg 
    if asuransi == True:
        hasil += 3000
    return hasil


# Memanggil fungsi kirim
hasil1 = hitung_ongkir(berat_kg=5, kota="boyolali")
print(f"Hasil ongkir 1 = {hasil1}")

hasil2 = hitung_ongkir(berat_kg=2, kota="semarang", asuransi=True)
print(f"Hasil ongkir 2 = {hasil2}")
