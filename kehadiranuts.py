import os  #membuat folder
import csv #menulis file
import json  
import logging #mencatat pesan informasi/eror ke terminal

logging.basicConfig( 
    level=logging.INFO,
    format='%(levelname)s: %(message)s'  # untuk menentukan format output padda log
)

folder = "data"
if not os.path.exists(folder):
    os.makedirs(folder)
    logging.info("Folder 'data' berhasil dibuat.")
else:
    logging.info("Folder 'data' sudah ada, lanjut proses.")

#membuat portable antara OS
csv_file = os.path.join(folder, "presensi.csv") 
json_file = os.path.join(folder, "ringkasan.json")

#Menulis file  berisi data kehadiran
try:
    with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["nim", "nama", "hadir_uts"])
        writer.writerow(["23001", "Nabila", 1])
        writer.writerow(["23002", "Rafi", 0])
        writer.writerow(["23003", "Lina", 1])
    logging.info("Data presensi berhasil ditulis ke presensi.csv.")
except Exception as e:
    logging.error(f"Gagal menulis file CSV: {e}")

#Membaca kembali CSV, menghitung total dan persentase
try:
    total = 0
    hadir = 0
    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)   #untuk membaca csv dan statistik
        for row in reader:
            total += 1
            if int(row["hadir_uts"]) == 1:
                hadir += 1

    persentase = (hadir / total * 100) if total > 0 else 0

    ringkasan = {  #menyimpan ringkasan ke file json
        "total_mahasiswa": total,
        "jumlah_hadir": hadir,
        "persentase_hadir": f"{persentase:.2f}%"
    }

    with open(json_file, mode='w', encoding='utf-8') as jf:
        json.dump(ringkasan, jf, indent=4)

    logging.info("Ringkasan kehadiran berhasil disimpan ke ringkasan.json.")
except Exception as e:
    logging.error(f"Gagal membaca/menghitung data: {e}")