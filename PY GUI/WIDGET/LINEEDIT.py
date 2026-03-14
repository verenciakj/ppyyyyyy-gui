import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QMainWindow
from PyQt6.QtCore import Qt
# from qt_core kita akan ambil event (check event)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("List Widget PyGUI")
        self.setFixedSize(400, 400)
        lineEdit = QLineEdit()
        lineEdit.setMaxLength(1000)
        lineEdit.setPlaceholderText("Masukkan Text disini....")
        lineEdit.setStyleSheet("background-color: red; color: white; font-size: 20px; font-weight: bold;")

        lineEdit.returnPressed.connect(self.returnPressed)
        lineEdit.selectionChanged.connect(self.selectionChanged)
        lineEdit.textChanged.connect(self.textChanged)
        lineEdit.textEdited.connect(self.textEdited)

        self.setCentralWidget(lineEdit)
    
    def returnPressed(self):
        print("Tombol enter ditekan")
        self.centralWidget().setText("Data anda sudah disimpan")
    def selectionChanged(self):
        print("text dipilih")
        print(self.centralWidget().text())
    def textChanged(self,s):
        print("text berubah")
        print(s)
    def textEdited(self,s):
        print("text di edit")
        print(s)
       
    
    
       
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()