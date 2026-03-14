import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QMessageBox
)

class KonversiSuhu(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Konversi Suhu dan Rata-rata")

        self.label = QLabel("Masukkan suhu dalam Celcius (pisah dengan koma):")
        self.input_suhu = QLineEdit()

        self.button = QPushButton("Konversi dan Hitung Rata-rata")
        self.button.clicked.connect(self.proses_suhu)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input_suhu)
        layout.addWidget(self.button)
        self.setLayout(layout)

    def proses_suhu(self):
        text = self.input_suhu.text()
        try:
            # Ambil list suhu, hapus spasi, ubah ke float
            list_suhu = [float(s.strip()) for s in text.split(",") if s.strip() != ""]

            if not list_suhu:
                raise ValueError("Tidak ada suhu yang valid.")

            # Konversi tiap suhu ke Fahrenheit dan Kelvin
            hasil_konversi = []
            for c in list_suhu:
                f = c * 9/5 + 32
                k = c + 273.15
                hasil_konversi.append((c, f, k))

            # Hitung rata-rata suhu Celcius
            rata_c = sum(list_suhu) / len(list_suhu)

            # Buat pesan hasil
            pesan = "Konversi suhu:\n"
            for i, (c, f, k) in enumerate(hasil_konversi, 1):
                pesan += f"{i}. {c}°C = {f:.2f}°F = {k:.2f}K\n"
            pesan += f"\nRata-rata suhu (°C): {rata_c:.2f}"

            QMessageBox.information(self, "Hasil Konversi dan Rata-rata", pesan)

        except ValueError:
            QMessageBox.warning(self, "Error", "Masukkan suhu valid, pisahkan dengan koma.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KonversiSuhu()
    window.show()
    sys.exit(app.exec())