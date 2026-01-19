import sys
from PyQt6.QtWidgets import QApplication, QMessageBox, QTableWidgetItem
from PyQt6.QtCore import QDate
import model
from view import KerupukView


class KerupukController(KerupukView):
    """
    Controller aplikasi Kerupukku.
    Mengatur logika aplikasi dan interaksi pengguna.
    """

    def __init__(self):
        super().__init__()
        self.selected_id = None  # Menyimpan ID data yang dipilih

        # Menghubungkan event dengan fungsi
        self.table.cellClicked.connect(self.row_dipilih)
        self.btn_simpan.clicked.connect(self.simpan_atau_update)
        self.btn_hapus.clicked.connect(self.hapus)
        self.btn_laporan.clicked.connect(self.laporan_per_bulan)
        self.btn_struk.clicked.connect(self.cetak_struk)
        self.search_input.textChanged.connect(self.cari_data)

        self.tampil()  # Menampilkan data saat aplikasi dibuka

    def tampil(self):
        """
        Menampilkan seluruh data dari database ke tabel.
        """
        data = model.get_all_data()
        self.table.setRowCount(len(data))
        for i, item in enumerate(data):
            self.table.setItem(i, 0, QTableWidgetItem(str(item.get("id", ""))))
            self.table.setItem(i, 1, QTableWidgetItem(item.get("nama_pelanggan", "")))
            self.table.setItem(i, 2, QTableWidgetItem(item.get("jenis_kerupuk", "")))
            self.table.setItem(i, 3, QTableWidgetItem(str(item.get("jumlah", ""))))
            self.table.setItem(i, 4, QTableWidgetItem(item.get("tanggal_pesan", "")))
            self.table.setItem(i, 5, QTableWidgetItem(item.get("tanggal_kirim", "")))

    def simpan_atau_update(self):
        """
        Menyimpan data baru atau memperbarui data yang dipilih.
        """
        nama = self.nama_input.text().strip()
        jenis = self.jenis_input.currentText()
        jumlah_text = self.jumlah_input.text().strip()

        if not nama or not jumlah_text:
            QMessageBox.warning(self, "Peringatan", "Nama dan jumlah harus diisi!")
            return

        try:
            jumlah = int(jumlah_text)
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Jumlah harus berupa angka!")
            return

        tanggal_pesan = QDate.currentDate().toString("yyyy-MM-dd")
        tanggal_kirim = self.tanggal_kirim_input.date().toString("yyyy-MM-dd")

        if self.selected_id:
            # UPDATE
            res = model.update_data(self.selected_id, nama, jenis, jumlah, tanggal_pesan, tanggal_kirim)
            if res and res.status_code in (200, 204):
                QMessageBox.information(self, "Sukses", "Data berhasil diperbarui!")
                self.clear()
                self.tampil()
            else:
                err = res.text if res else "Tidak ada respons"
                QMessageBox.warning(self, "Gagal Update", f"Update gagal (status {res.status_code if res else '?'}) :\n{err}")
        else:
            # INSERT
            res = model.insert_data(nama, jenis, jumlah, tanggal_pesan, tanggal_kirim)
            if res and res.status_code in (200, 201):
                QMessageBox.information(self, "Sukses", "Pesanan berhasil disimpan!")
                self.clear()
                self.tampil()
            else:
                err = res.text if res else "Tidak ada respons"
                QMessageBox.warning(self, "Gagal Simpan", f"Simpan gagal (status {res.status_code if res else '?'}) :\n{err}")

    def hapus(self):
        if not self.selected_id:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus terlebih dahulu.")
            return

        reply = QMessageBox.question(self, "Konfirmasi", "Yakin ingin menghapus data ini?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            res = model.delete_data(self.selected_id)
            if res and res.status_code in (200, 204):
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
                self.clear()
                self.tampil()
            else:
                err = res.text if res else "Tidak ada respons"
                QMessageBox.warning(self, "Gagal Hapus", f"Hapus gagal:\n{err}")

    def row_dipilih(self, row, column):
        self.selected_id = self.table.item(row, 0).text()
        self.nama_input.setText(self.table.item(row, 1).text())
        jenis = self.table.item(row, 2).text()
        idx = self.jenis_input.findText(jenis)
        if idx >= 0:
            self.jenis_input.setCurrentIndex(idx)
        self.jumlah_input.setText(self.table.item(row, 3).text())
        
        tgl_kirim_str = self.table.item(row, 5).text()
        if tgl_kirim_str:
            self.tanggal_kirim_input.setDate(QDate.fromString(tgl_kirim_str, "yyyy-MM-dd"))
        
        self.btn_simpan.setText("✏️ Update")

    def clear(self):
        self.selected_id = None
        self.nama_input.clear()
        self.jenis_input.setCurrentIndex(0)
        self.jumlah_input.clear()
        self.tanggal_kirim_input.setDate(QDate.currentDate())
        self.btn_simpan.setText("💾 Simpan")
        self.nama_input.setFocus()

    # ========== Fitur Tambahan ==========

    def cari_data(self):
        keyword = self.search_input.text().lower().strip()
        for row in range(self.table.rowCount()):
            nama = (self.table.item(row, 1) or "").text().lower()
            self.table.setRowHidden(row, keyword not in nama)

    def laporan_per_bulan(self):
        data = model.get_all_data()
        if not data:
            QMessageBox.information(self, "Laporan", "Belum ada data sama sekali.")
            return

        bulan_idx = self.bulan_combo.currentIndex() + 1
        tahun = self.tahun_spin.value()
        prefix = f"{tahun}-{bulan_idx:02d}"

        filtered = [d for d in data if d.get("tanggal_pesan", "").startswith(prefix)]

        if not filtered:
            QMessageBox.information(self, "Laporan", f"Tidak ada data di {self.bulan_combo.currentText()} {tahun}")
            return

        total_pesanan = len(filtered)
        total_kerupuk = sum(int(d.get("jumlah", 0)) for d in filtered)
        kering = sum(1 for d in filtered if d.get("jenis_kerupuk", "").lower() == "kering")
        basah  = sum(1 for d in filtered if d.get("jenis_kerupuk", "").lower() == "basah")

        msg = (
            f"📊 Laporan {self.bulan_combo.currentText()} {tahun}\n\n"
            f"Total Pesanan     : {total_pesanan}\n"
            f"Total Kerupuk     : {total_kerupuk} pcs\n"
            f"Kerupuk Kering    : {kering} pesanan\n"
            f"Kerupuk Basah     : {basah} pesanan"
        )
        QMessageBox.information(self, "Laporan Penjualan", msg)

    def cetak_struk(self):
        if not self.selected_id:
            QMessageBox.warning(self, "Peringatan", "Pilih pesanan terlebih dahulu untuk cetak struk.")
            return

        nama   = self.nama_input.text()
        jenis  = self.jenis_input.currentText()
        try:
            jumlah = int(self.jumlah_input.text())
        except:
            QMessageBox.warning(self, "Error", "Jumlah tidak valid.")
            return

        tgl_pesan = QDate.currentDate().toString("yyyy-MM-dd")
        tgl_kirim = self.tanggal_kirim_input.date().toString("yyyy-MM-dd")

        harga_satuan = 20000 if jenis.lower() == "kering" else 10000
        total_harga  = harga_satuan * jumlah

        struk = (
            "====================================\n"
            "       STRUK PEMESANAN KERUPUKKU\n"
            "====================================\n"
            f"Nama Pelanggan : {nama}\n"
            f"Jenis Kerupuk  : {jenis}\n"
            f"Jumlah Pesanan : {jumlah} pcs\n"
            f"Harga Satuan   : Rp {harga_satuan:,}\n"
            f"Total Harga    : Rp {total_harga:,}\n"
            f"Tanggal Pesan  : {tgl_pesan}\n"
            f"Tanggal Kirim  : {tgl_kirim}\n"
            "------------------------------------\n"
            "    Terima kasih telah berbelanja!\n"
            "===================================="
        )

        QMessageBox.information(self, "Struk Pemesanan", struk)

        try:
            with open("struk.txt", "w", encoding="utf-8") as f:
                f.write(struk)
        except Exception as e:
            QMessageBox.warning(self, "Peringatan", f"Gagal menyimpan struk ke file:\n{e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KerupukController()
    window.show()
    sys.exit(app.exec())