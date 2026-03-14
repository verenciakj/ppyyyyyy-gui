import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QMessageBox
)

class KonversiIDRtoUSD(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Konversi Rupiah ke USD")

        self.label_rupiah = QLabel("Masukkan jumlah Rupiah (IDR):")
        self.input_rupiah = QLineEdit()

        self.label_kurs = QLabel("Masukkan kurs USD (contoh: 15000):")
        self.input_kurs = QLineEdit()

        self.button = QPushButton("Konversi")
        self.button.clicked.connect(self.konversi)

        layout = QVBoxLayout()
        layout.addWidget(self.label_rupiah)
        layout.addWidget(self.input_rupiah)
        layout.addWidget(self.label_kurs)
        layout.addWidget(self.input_kurs)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def konversi(self):
        try:
            rupiah = float(self.input_rupiah.text())
            kurs = float(self.input_kurs.text())

            if rupiah < 0 or kurs <= 0:
                raise ValueError("Nilai tidak boleh negatif atau nol.")
                return

            usd = rupiah / kurs
            QMessageBox.information(self, "Hasil Konversi", f"Rp {rupiah:,.2f} = USD {usd:,.2f}")

        except ValueError:
            QMessageBox.warning(self, "Error", "Masukkan nilai dan kurs yang valid (angka positif).")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KonversiIDRtoUSD()
    window.show()
    sys.exit(app.exec())
