from PyQt6.QtWidgets import QApplication, QMainWindow,QLineEdit,QLabel,QPushButton,QVBoxLayout,QHBoxLayout,QMessageBox,QWidget
import sys

class MainWindow(QWidget):
    def __init__ (self):
        super().__init__()
        
        self.setWindowTitle("Even or Odd Number Checker")
        
        label=QLabel("Input a Number")
        self.input1=QLineEdit()
        
        button=QPushButton("Show Result")
        button.clicked.connect(self.calc)
        
        layouth=QHBoxLayout()
        layoutv=QVBoxLayout()
        
        layoutv.addWidget(label)
        layouth.addWidget(self.input1)
        
        layoutv.addLayout(layouth)
        layoutv.addWidget(button)
        
        self.setLayout(layoutv)
        
    def calc(self):
        a=self.input1.text()
        
        
        if not a.isdigit():
            QMessageBox.warning(self, "Error", "Please Enter Number")
            return
       
        
        if int(a)%2 == 0:
            QMessageBox.information(self, "Result", f"{a} is an even number")
            
        else: QMessageBox.information(self,"result", f"{a} is an odd number")
        
        
app=QApplication(sys.argv)
window=MainWindow()
window.show()
app.exec()
        
            