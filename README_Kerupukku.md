
# 📦 Aplikasi Pencatatan Pemesanan Kerupuk - Kerupukku

## 🧾 Deskripsi
**Kerupukku** adalah aplikasi berbasis desktop yang dibuat menggunakan **Python (PyQt6)** untuk membantu proses pencatatan pemesanan kerupuk secara digital.  
Aplikasi ini memudahkan pengguna untuk mencatat, menyimpan, mengedit, dan menghapus data pemesanan secara cepat, serta menampilkan laporan penjualan bulanan dan mencetak struk pembelian otomatis.

Proyek ini dikembangkan untuk memenuhi tugas akhir mata kuliah **Pemrograman Visual** di **Politeknik Negeri Pontianak**.

---

## 👨‍💻 Pengembang
- **Nama:** Nazriel Putra Febrinanda  
- **Dosen Pengampu:** Safri Adam, S.Kom., M.Kom.  
- **Mata Kuliah:** Pemrograman Visual  

---

## ⚙️ Fitur Utama
1. 📝 **Input & Simpan Pemesanan**  
   Pengguna dapat memasukkan data pesanan lengkap (nama, jenis kerupuk, jumlah, tanggal kirim).

2. 🔁 **Edit & Hapus Data**  
   Data yang salah bisa diperbarui atau dihapus langsung dari tabel.

3. 📊 **Laporan Penjualan per Bulan**  
   Aplikasi menampilkan jumlah total pesanan dan kategori kerupuk untuk setiap bulan.

4. 🧾 **Cetak Struk Otomatis**  
   Menampilkan dan menyimpan struk pembelian pelanggan dalam format teks.

5. 🔍 **Fitur Pencarian Cepat**  
   Memudahkan pengguna mencari data pelanggan dari tabel.

6. 📅 **Tanggal Otomatis & Kalender**  
   Tanggal pemesanan diambil otomatis dari sistem, dan tanggal pengiriman bisa dipilih dari kalender.

7. ☁️ **Integrasi Supabase Database**  
   Semua data tersimpan di database online (Supabase) sehingga aman dan mudah diakses.

---

## 🧠 Struktur Program
Program mengikuti pola **MVC (Model-View-Controller)**:
```
📂 TokoKerupuk/
│
├── main.py          # Controller utama
├── model.py         # Koneksi & operasi database (Supabase)
├── view.py          # Desain tampilan aplikasi (UI)
├── icon/            # Folder ikon (kalender, simpan, dll)
└── README.md        # Dokumentasi proyek
```

---

## 🪄 Teknologi yang Digunakan
- **Python 3.12+**
- **PyQt6**
- **Requests (untuk koneksi API Supabase)**
- **Supabase Database (PostgreSQL cloud)**

---

## 🚀 Cara Menjalankan Aplikasi
### 1️⃣ Instal Dependensi
Pastikan sudah menginstal Python.  
Lalu buka terminal di folder proyek dan jalankan:
```bash
pip install PyQt6 requests
```

### 2️⃣ Jalankan Aplikasi
```bash
python main.py
```

### 3️⃣ (Opsional) Build ke EXE
Gunakan `pyinstaller` jika ingin membuat versi executable:
```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --icon=icon.ico main.py
```

---

## 💾 Koneksi Database
Aplikasi ini menggunakan **Supabase REST API**.  
Pastikan kamu telah menambahkan:
- `SUPABASE_URL`
- `SUPABASE_KEY`

di dalam file `model.py`.

---

## 📈 Contoh Laporan Bulanan
```
📊 Laporan Penjualan Bulan Januari 2026

Total Pesanan: 15
Total Kerupuk Dipesan: 120
Kerupuk Kering: 8 pesanan
Kerupuk Basah: 7 pesanan
```

---

## 📄 Lisensi
Proyek ini dibuat untuk tujuan pembelajaran dan dapat digunakan bebas untuk pengembangan pribadi atau akademik.
