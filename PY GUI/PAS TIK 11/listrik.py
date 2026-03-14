from PyQt6.QtWidgets import QApplication,QLineEdit,QMainWindow,QVBoxLayout,QPushButton,QMessageBox,QWidget
import sys

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        self.inputpemakaian=QLineEdit()
        self.inputpemakaian.setPlaceholderText("Masukkan pemakaian(kwh)")
        
        self.inputhargalistrik=QLineEdit()
        self.inputhargalistrik.setPlaceholderText("Masukkan harga listrik per kwh (Rp)")
        
        self.inputtarifppn=QLineEdit()
        self.inputtarifppn.setPlaceholderText("Masukkan harga listrik per kwh (Rp)")
        
        self.button=QPushButton("Result")
        self.button.clicked.connect(self.hitung)
        
        layout=QVBoxLayout()
        layout.addWidget(self.inputpemakaian)
        layout.addWidget(self.inputhargalistrik)
        layout.addWidget(self.inputtarifppn)
        layout.addWidget(self.button)
        self.setLayout(layout)
        
        
    def hitung (self):
        a=self.inputpemakaian.text()
        b=self.inputhargalistrik.text()
        c=self.inputtarifppn.text()
        
        if not a.isdigit() and not b.isdigit() and not c.isdigit():
            QMessageBox.warning(self, "Error", "Please Input Number")
            
            return
        
        hargaawal= float(a)*float(b)
        kenappn= float(hargaawal)*float(c)/100
        hargaakhir=float(hargaawal)+float(kenappn)
        
        QMessageBox.information(self, "Result", f"Jumlah yang perlu anda bayarkan sebesar Rp {hargaakhir:,.2f} ")
        
    
        
        
        
        

app=QApplication(sys.argv)
window=MainWindow()
window.show()
app.exec()