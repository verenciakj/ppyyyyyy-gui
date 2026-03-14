import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QMessageBox
)
import math

class PythagorasApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hitung Sisi Miring (Pythagoras)")

        # Komponen UI
        self.label1 = QLabel("Masukkan sisi a:")
        self.input1 = QLineEdit()

        self.label2 = QLabel("Masukkan sisi b:")
        self.input2 = QLineEdit()

        self.button = QPushButton("Hitung Sisi Miring")
        self.button.clicked.connect(self.hitung_hipotenusa)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.label1)
        layout.addWidget(self.input1)
        layout.addWidget(self.label2)
        layout.addWidget(self.input2)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def hitung_hipotenusa(self):
        a_text = self.input1.text()
        b_text = self.input2.text()

        try:
            a = float(a_text)
            b = float(b_text)

            if a <= 0 or b <= 0:
                raise ValueError("Nilai sisi harus lebih dari 0.")

            c = math.sqrt(a ** 2 + b ** 2)
            QMessageBox.information(self, "Hasil", f"Sisi miring (c) = {c:.2f}")

        except ValueError:
            QMessageBox.warning(self, "Error", "Masukkan angka yang valid dan lebih dari nol.")

# Jalankan aplikasi
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PythagorasApp()
    window.show()
    sys.exit(app.exec())