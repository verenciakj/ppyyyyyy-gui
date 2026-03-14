from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QLineEdit, QPushButton, QMessageBox
)
import sys

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gandakan Nilai")

        self.input = QLineEdit()
        self.input.setPlaceholderText("Masukkan angka")

        self.button = QPushButton("Gandakan")
        self.button.clicked.connect(self.gandakan_nilai)

        layout = QVBoxLayout()
        layout.addWidget(self.input)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def gandakan_nilai(self):
        try:
            nilai = float(self.input.text())
            hasil = nilai * 2
            QMessageBox.information(self, "Hasil", f"Hasil penggandaan: {hasil}")
        except ValueError:
            QMessageBox.warning(self, "Error", "Masukkan angka yang valid.")

# Jalankan aplikasi
app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
