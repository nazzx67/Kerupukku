import requests

SUPABASE_URL = "https://avtoylinrvvtvbcshftw.supabase.co/rest/v1/pemesanan"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImF2dG95bGlucnZ2dHZiY3NoZnR3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjczMTEzODgsImV4cCI6MjA4Mjg4NzM4OH0.rlld9YiiRA9gqdtTmosL176b9wYL8NnQGF6wjqQuJ3A"

HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=minimal"  # Agar response lebih ringan
}


def get_all_data():
    """
    Mengambil seluruh data pemesanan dari database Supabase.

    Return:
        list: Data pemesanan dalam bentuk list of dictionary
    """
    res = requests.get(SUPABASE_URL, headers=HEADERS)
    if res.status_code == 200:
        return res.json()

    # Jika gagal mengambil data
    print("Gagal mengambil data:", res.status_code, res.text)
    return []


def insert_data(nama, jenis, jumlah, tanggal_pesan, tanggal_kirim):
    """
    Menyimpan data pemesanan baru ke database.

    Parameter:
        nama (str)           : Nama pelanggan
        jenis (str)          : Jenis kerupuk
        jumlah (int)         : Jumlah pesanan
        tanggal_pesan (str) : Tanggal pemesanan
        tanggal_kirim (str) : Tanggal pengiriman
    """
    data = {
        "nama_pelanggan": nama,
        "jenis_kerupuk": jenis,
        "jumlah": jumlah,
        "tanggal_pesan": tanggal_pesan,
        "tanggal_kirim": tanggal_kirim
    }
    return requests.post(SUPABASE_URL, headers=HEADERS, json=data)


def update_data(id, nama, jenis, jumlah, tanggal_pesan, tanggal_kirim):
    """
    Memperbarui data pemesanan berdasarkan ID.

    Parameter:
        id (int)             : ID data yang akan diperbarui
    """
    url = f"{SUPABASE_URL}?id=eq.{id}"
    data = {
        "nama_pelanggan": nama,
        "jenis_kerupuk": jenis,
        "jumlah": jumlah,
        "tanggal_pesan": tanggal_pesan,
        "tanggal_kirim": tanggal_kirim
    }
    return requests.patch(url, headers=HEADERS, json=data)


def delete_data(id):
    """
    Menghapus data pemesanan berdasarkan ID.

    Parameter:
        id (int): ID data yang akan dihapus
    """
    url = f"{SUPABASE_URL}?id=eq.{id}"
    return requests.delete(url, headers=HEADERS)