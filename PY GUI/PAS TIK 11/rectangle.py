from PyQt6.QtWidgets import QApplication, QMainWindow,QLineEdit,QLabel,QPushButton,QVBoxLayout,QHBoxLayout,QMessageBox,QWidget
import sys

class MainWindow(QWidget):
    def __init__ (self):
        super().__init__()
        
        self.setWindowTitle("Area Of Rectangle")
        
        label=QLabel("Input Width and Length")
        self.input1=QLineEdit()
        self.input1.setPlaceholderText("Input Number")
        label2=QLabel("x")
        self.input2=QLineEdit()
        self.input2.setPlaceholderText("Input Number")
        
        button=QPushButton("Show Result")
        button.clicked.connect(self.calc)
        
        layouth=QHBoxLayout()
        layoutv=QVBoxLayout()
        
        layoutv.addWidget(label)
        layouth.addWidget(self.input1)
        layouth.addWidget(label2)
        layouth.addWidget(self.input2)
        
        layoutv.addLayout(layouth)
        layoutv.addWidget(button)
        
        self.setLayout(layoutv)
        
    def calc(self):
        a=self.input1.text()
        b=self.input2.text()
        
        if not a.isdigit() and not b.isdigit():
            QMessageBox.warning(self, "Error", "Please Enter Number")
            return
        
        p=int(a)
        l=int(b)
        result=p*l
        QMessageBox.information(self, "Result", f"The Area of Rectangle is {result}.")
        
            
        
        
    
        

app=QApplication(sys.argv)
window=MainWindow()
window.show()
app.exec()