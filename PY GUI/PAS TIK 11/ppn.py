import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QMessageBox
)

class HitungBelanja(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hitung Total Belanja")

        self.label_harga = QLabel("Harga Barang (per item):")
        self.input_harga = QLineEdit()

        self.label_jumlah = QLabel("Jumlah Barang:")
        self.input_jumlah = QLineEdit()

        self.label_diskon = QLabel("Diskon (%) (contoh: 10 untuk 10%):")
        self.input_diskon = QLineEdit()

        self.label_ppn = QLabel("PPN (%) (contoh: 10 untuk 10%):")
        self.input_ppn = QLineEdit()

        self.button = QPushButton("Hitung Total")
        self.button.clicked.connect(self.hitung_total)

        layout = QVBoxLayout()
        layout.addWidget(self.label_harga)
        layout.addWidget(self.input_harga)
        layout.addWidget(self.label_jumlah)
        layout.addWidget(self.input_jumlah)
        layout.addWidget(self.label_diskon)
        layout.addWidget(self.input_diskon)
        layout.addWidget(self.label_ppn)
        layout.addWidget(self.input_ppn)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def hitung_total(self):
        try:
            harga = float(self.input_harga.text())
            jumlah = int(self.input_jumlah.text())
            diskon = float(self.input_diskon.text())
            ppn = float(self.input_ppn.text())

            if harga < 0 or jumlah < 0 or diskon < 0 or ppn < 0:
                raise ValueError("Nilai tidak boleh negatif.")

            subtotal = harga * jumlah
            diskon_rp = subtotal * (diskon / 100)
            total_setelah_diskon = subtotal - diskon_rp
            ppn_rp = total_setelah_diskon * (ppn / 100)
            total_bayar = total_setelah_diskon + ppn_rp

            pesan = (
                f"Subtotal: Rp {subtotal:,.2f}\n"
                f"Diskon ({diskon}%): Rp {diskon_rp:,.2f}\n"
                f"Total setelah diskon: Rp {total_setelah_diskon:,.2f}\n"
                f"PPN ({ppn}%): Rp {ppn_rp:,.2f}\n"
                f"Total Bayar: Rp {total_bayar:,.2f}"
            )
            QMessageBox.information(self, "Hasil Perhitungan", pesan)

        except ValueError as e:
            QMessageBox.warning(self, "Error", f"Input tidak valid atau kosong.\n{str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HitungBelanja()
    window.show()
    sys.exit(app.exec())