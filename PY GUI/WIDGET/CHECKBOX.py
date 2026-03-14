import sys
from PyQt6.QtWidgets import QApplication, QWidget, QCheckBox, QMainWindow
from PyQt6.QtCore import Qt
# from qt_core kita akan ambil event (check event)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CheckBox PyGUI")
        self.setFixedSize(400, 300)

        checkBox = QCheckBox("CheckBox PyGUI") 
        checkBox.setCheckState(Qt.CheckState.PartiallyChecked)
        checkBox.stateChanged.connect(self.showState)       
        self.setCentralWidget(checkBox)

        #Qt.CheckState.Checked Item is checked 2
        #Qt.CheckState.Unchecked Item is unchecked 0
        #Qt.CheckState.PartiallyChecked Item is partially checked 1

    def showState(self, s):
        print(Qt.CheckState(s) == Qt.CheckState.PartiallyChecked)
        print(s)

       
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()