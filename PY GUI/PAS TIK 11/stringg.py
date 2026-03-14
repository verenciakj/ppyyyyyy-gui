import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel

class StringAdder(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Penjumlah String")
        self.setGeometry(100, 100, 300, 150)

        # Layout
        layout = QVBoxLayout()

        # Input fields
        self.input1 = QLineEdit(self)
        self.input1.setPlaceholderText("Masukkan string pertama")
        self.input2 = QLineEdit(self)
        self.input2.setPlaceholderText("Masukkan string kedua")

        # Tombol
        self.button = QPushButton("Gabungkan")
        self.button.clicked.connect(self.gabungkan_string)

        # Label hasil
        self.result_label = QLabel("Hasil: ")

        # Tambahkan ke layout
        layout.addWidget(self.input1)
        layout.addWidget(self.input2)
        layout.addWidget(self.button)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def gabungkan_string(self):
        str1 = self.input1.text()
        str2 = self.input2.text()
        hasil = str1 + str2
        self.result_label.setText(f"Hasil: {hasil}")

# Jalankan aplikasi

app = QApplication(sys.argv)
window = StringAdder()
window.show()
app.exec()