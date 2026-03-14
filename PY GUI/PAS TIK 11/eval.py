import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QMessageBox
)

class KalkulatorEkspresi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Evaluasi Ekspresi Matematika")

        # Komponen UI
        self.label = QLabel("Masukkan ekspresi (contoh: 2 + 3 * 4):")
        self.input_ekspresi = QLineEdit()
        self.button = QPushButton("Hitung")
        self.button.clicked.connect(self.hitung_ekspresi)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input_ekspresi)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def hitung_ekspresi(self):
        ekspresi = self.input_ekspresi.text()

        try:
            hasil = eval(ekspresi)
            QMessageBox.information(self, "Hasil", f"Hasil: {hasil}")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Ekspresi tidak valid.\n{str(e)}")

# Jalankan aplikasi
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KalkulatorEkspresi()
    window.show()
    sys.exit(app.exec())
