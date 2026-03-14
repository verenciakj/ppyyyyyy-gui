import sys
from PyQt6.QtWidgets import QApplication, QWidget, QListWidget, QMainWindow
from PyQt6.QtCore import Qt
# from qt_core kita akan ambil event (check event)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("List Widget PyGUI")
        self.setFixedSize(400, 200)
        listWidget = QListWidget()
        listWidget.addItems(["SM", "S", "M", "L", "XL"])
        listWidget.currentItemChanged.connect(self.checkIndex)
        listWidget.currentTextChanged.connect(self.checkText)
        
        self.setCentralWidget(listWidget)

    def checkIndex(self, i):
            print(i.text())
    def checkText(self, t):
            print(t)
    
       
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()