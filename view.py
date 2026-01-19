from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QDateEdit, QComboBox, QSpinBox,
    QTableWidgetItem, QFrame
)
from PyQt6.QtCore import QDate, Qt
from PyQt6.QtGui import QFont, QColor, QPalette


class KerupukView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kerupukku")
        self.resize(750, 520)

        # Warna latar belakang
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#0042A5"))
        self.setPalette(palette)

        layout = QVBoxLayout(self)
        self.setLayout(layout)

        # Judul
        title = QLabel("📦 Aplikasi Pencatatan Pemesanan - Kerupukku")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        layout.addWidget(title)

        # Garis pemisah
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        layout.addWidget(line)

        # ==================== FORM INPUT ====================

        self.nama_input = QLineEdit(placeholderText="Nama Pelanggan")

        self.jenis_input = QComboBox()
        self.jenis_input.addItems(["Kering", "Basah"])

        self.jumlah_input = QLineEdit(placeholderText="Jumlah Pesanan")

        # Tanggal Pesan otomatis (tidak bisa diubah)
        self.tanggal_pesan_label = QLabel(QDate.currentDate().toString("yyyy-MM-dd"))

        # Tanggal Pengiriman bisa dipilih
        self.tanggal_kirim_input = QDateEdit()
        self.tanggal_kirim_input.setCalendarPopup(True)
        self.tanggal_kirim_input.setDate(QDate.currentDate())

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Cari nama pelanggan...")
        layout.addWidget(self.search_input)


        form_layout = QVBoxLayout()
        form_layout.setSpacing(5)
        form_layout.setContentsMargins(10, 10, 10, 10)

        for label, widget in [
            ("Tanggal Pesan (otomatis):", self.tanggal_pesan_label),
            ("Nama Pelanggan:", self.nama_input),
            ("Jenis Kerupuk:", self.jenis_input),
            ("Jumlah Pesanan:", self.jumlah_input),
            ("Tanggal Pengiriman:", self.tanggal_kirim_input)
        ]:
            form_layout.addWidget(QLabel(label))
            form_layout.addWidget(widget)


        form_frame = QFrame()
        form_frame.setLayout(form_layout)
        form_frame.setStyleSheet("""

            QLineEdit, QComboBox, QDateEdit {
                background-color: #ffffff;
                color: #000000;
                border: 2px solid #b0b0b0;
                border-radius: 6px;
                padding: 6px;
                font-size: 11pt;
            }

            QLineEdit:focus, QComboBox:focus, QDateEdit:focus {
                border: 2px solid #0078d7;
                background-color: #f0f8ff;
            }

            QDateEdit QAbstractItemView {
                background-color: white;
                color: black;
                selection-background-color: #2196F3;
                selection-color: white;
            }
        """)

        layout.addWidget(form_frame)

        # ==================== TOMBOL CRUD ====================
        self.btn_simpan = QPushButton("💾 Simpan")
        self.btn_hapus = QPushButton("🗑️ Hapus")
        self.btn_laporan = QPushButton("📊 Laporan Per Bulan")
        self.btn_struk = QPushButton("🧾 Cetak Struk")

        # Warna tombol
        self.btn_simpan.setStyleSheet("background-color:#4CAF50;color:white;font-weight:bold;")
        self.btn_hapus.setStyleSheet("background-color:#F44336;color:white;font-weight:bold;")
        self.btn_laporan.setStyleSheet("background-color:#673AB7;color:white;font-weight:bold;")
        self.btn_struk.setStyleSheet("background-color:#009688;color:white;font-weight:bold;")

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.btn_simpan)
        btn_layout.addWidget(self.btn_hapus)
        btn_layout.addWidget(self.btn_laporan)
        btn_layout.addWidget(self.btn_struk)
        layout.addLayout(btn_layout)


        # ==================== FILTER LAPORAN ====================
        bulan_label = QLabel("Bulan:")
        self.bulan_combo = QComboBox()
        self.bulan_combo.addItems([
            "Januari", "Februari", "Maret", "April", "Mei", "Juni",
            "Juli", "Agustus", "September", "Oktober", "November", "Desember"
        ])

        tahun_label = QLabel("Tahun:")
        self.tahun_spin = QSpinBox()
        self.tahun_spin.setRange(2020, 2100)
        self.tahun_spin.setValue(QDate.currentDate().year())

        bulan_tahun_layout = QHBoxLayout()
        bulan_tahun_layout.addWidget(bulan_label)
        bulan_tahun_layout.addWidget(self.bulan_combo)
        bulan_tahun_layout.addWidget(tahun_label)
        bulan_tahun_layout.addWidget(self.tahun_spin)
        layout.addLayout(bulan_tahun_layout)

        # ==================== TABEL ====================
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Nama", "Jenis", "Jumlah", "Tanggal Pesan", "Tanggal Kirim"])
        layout.addWidget(QLabel("Data Pesanan:"))
        layout.addWidget(self.table)
