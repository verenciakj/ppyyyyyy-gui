from PyQt6.QtWidgets import QWidget,QPushButton,QLabel,QHBoxLayout,QVBoxLayout
from PyQt6.QtCore import Qt
from length import conversion
from weight import conversion2
from temperature import conversion3

class firsttab(QWidget):
    def __init__ (self):
        super().__init__()
        self.setWindowTitle("UNIT CONVERSION")
        self.setFixedSize(400,100)
        
        header=QLabel("Choose Unit")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        button1=QPushButton("Length")
        button1.clicked.connect(self.tolengthpage)
        
        button2=QPushButton("Weight")
        button2.clicked.connect(self.toweightpage)
        
        button3=QPushButton("Temperature")
        button3.clicked.connect(self.totemperaturepage)
        
        layouth=QHBoxLayout()
        layouth.addWidget(button1)
        layouth.addWidget(button2)
        layouth.addWidget(button3)
        
        layoutv=QVBoxLayout()
        layoutv.addWidget(header)
        layoutv.addLayout(layouth)
        
        self.setLayout(layoutv)
        
    def tolengthpage(self):
        self.secondwindow=conversion()
        self.secondwindow.show()
        
    def toweightpage(self):
        self.secondwindow=conversion2()
        self.secondwindow.show()
        
    def totemperaturepage(self):
        self.secondwindow=conversion3()
        self.secondwindow.show()   
            
        
        