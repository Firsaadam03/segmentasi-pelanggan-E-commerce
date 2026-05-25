print("=== Sistem Segmentasi Pelanggan E-Commerce ===")
nama = input("Masukkan nama lengkap: ").strip().title()
usia = int(input("Masukkan usia: "))
jumlah_transaksi = int(input("Masukkan jumlah transaksi dalam sebulan: "))
total_belanja = float(input("Masukkan total belanja (Rp): "))
pernah_komplain = (
    input("Apakah pernah komplain bulan ini? (ya/tidak): ").strip().lower()
)
jenis_kelamin = input("Masukkan jenis kelamin (pria/wanita): ").strip().lower()
perangkat = (
    input("Perangkat yang paling sering digunakan (mobile/web): ").strip().lower()
)
kategori_produk_favorit = (
    input("Kategori produk favorit (fashion/elektronik/kebutuhan rumah): ")
    .strip()
    .lower()
)
belanja_juta = total_belanja / 1_000_000
kode_id = nama[0].upper() + str(usia) + perangkat[:2].upper()
if usia < 25:
    segmen_usia = "Gen Z"
elif usia <= 40:
    segmen_usia = "Milennial"
else:
    segmen_usia = "Mature Customer"
if jumlah_transaksi >= 10:
    frekuensi = "High Frequency"
elif jumlah_transaksi >= 5:
    frekuensi = "Medium Frequency"
else:
    frekuensi = "Low Frequency"
if total_belanja >= 3_000_000:
    nilai_pelanggan = "Platinum"
elif total_belanja >= 1_000_000:
    nilai_pelanggan = "Gold"
else:
    nilai_pelanggan = "Silver"
if perangkat == "mobile":
    if kategori_produk_favorit == "fashion":
        segmen_preferensi = "Mobile Fashion Enthusiast"
    elif kategori_produk_favorit == "elektronik":
        segmen_preferensi = "Mobile Tech Hunter"
    else:
        segmen_preferensi = "Mobile Shopper"
elif perangkat == "web":
    if kategori_produk_favorit == "elektronik":
        segmen_preferensi = "Tech Savvy Web User"
    else:
        segmen_preferensi = "Web Explorer"
else:
    segmen_preferensi = "General User"
if (
    nilai_pelanggan == "Platinum"
    and frekuensi == "High Frequency"
    and pernah_komplain == "tidak"
):
    target_kampanye = True
else:
    target_kampanye = False
print("\n=== Ringkasan Segmentasi Pelanggan ===")
print("ID Pelanggan       :", kode_id)
print("Nama               :", nama)
print("Usia & Segmen      :", usia, "-", segmen_usia)
print("Jenis Kelamin      :", jenis_kelamin.capitalize())
print(
    "Total Belanja      : Rp",
    format(int(total_belanja), ",").replace(",", "."),
    f"({belanja_juta:.1f} juta)",
)
print("Frekuensi Transaksi:", frekuensi)
print("Nilai Pelanggan    :", nilai_pelanggan)
print("Segmen Preferensi  :", segmen_preferensi)
if target_kampanye:
    print("Status  : v Termasuk pelanggan prioritas untuk kampanye loyalitas.")
else:
    print("Status  : x Tidak termasuk prioritas kampanye, tetapi tetap dimonitor.")
if nilai_pelanggan == "Silver" and jumlah_transaksi <= 1:
    print("Peringatan: Pelanggan pasif, perlu intervensi khusus.")
