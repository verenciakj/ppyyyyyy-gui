import sys
from PyQt6.QtWidgets import QApplication, QWidget, QComboBox, QMainWindow
from PyQt6.QtCore import Qt
# from qt_core kita akan ambil event (check event)

class MainWindow(QMainWindow):
    
    def checkIndex(self,i):
            print(i)
    def checkText(self, t):
            print(t)
            
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ComboBox PyGUI")
        self.setFixedSize(400, 200)

        comboBox = QComboBox()
        comboBox.addItems(["SM", "S", "M", "L", "XL"])
        comboBox.currentIndexChanged.connect(self.checkIndex)
        comboBox.currentTextChanged.connect(self.checkText)
        comboBox.setEditable(True) #secara default tidak bisa di edit
        #need item more than 1
        self.setCentralWidget(comboBox)

    
    
       
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()