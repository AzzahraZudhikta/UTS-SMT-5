def jadwal_hari(hari): #digunakan untuk memanggil fungsi
    """Menampilkan jadwal kuliah berdasarkan hari."""
    jadwal = {
        "senin": ["Algoritma", "Matematika Dasar"],
        "selasa": ["Pemrograman Visual", "Struktur Data"],
        "rabu": ["Basis Data", "Jaringan Komputer"],
        "kamis": ["Pancasila", "Kewirausahaan"],
        "jumat": ["Pemrograman Web"]
    }

    # ubah ke huruf kecil agar pencarian tidak sensitif kapital
    hari = hari.lower()

    if hari in jadwal:      #mengecek hari yang di masukkan ke dlm data
        print(f"Jadwal hari {hari.capitalize()}:")
        for matkul in jadwal[hari]:
            print("-", matkul)
    else:
        print("Hari tidak ditemukan dalam jadwal.")


#pemanggilan fungsi
jadwal_hari("Selasa")
jadwal_hari("kamis")
