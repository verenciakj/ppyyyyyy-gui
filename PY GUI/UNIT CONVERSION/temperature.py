from PyQt6.QtWidgets import QMessageBox,QWidget,QLineEdit,QLabel,QPushButton,QComboBox,QListWidget,QVBoxLayout,QHBoxLayout

class conversion3(QWidget):
    def __init__(self):
        super().__init__()
        self.test()

    def test(self):
        self.setWindowTitle("Temperature Unit Conversion")
        self.setFixedSize(400,150)
        #main layout
        layout = QVBoxLayout()

        #base layout
        fromlayout = QHBoxLayout()

        #text and first combobox
        self.input = QLineEdit()
        self.input.setPlaceholderText("Insert number . . .")
        self.chose = QComboBox()
        self.chose.addItems(["Celcius","Fahrenheit","Kelvin","Reamur"])
        fromlayout.addWidget(self.input)
        fromlayout.addWidget(self.chose)

        #top title
        self.lupa = QLabel("Base Temperature")

        #layouting 
        layout.addWidget(self.lupa)
        layout.addLayout(fromlayout)

        #setting the layout
        self.setLayout(layout)

        #second title
        self.write = QLabel("Convert to:")
        layout.addWidget(self.write)

        #second combobox
        self.end = QComboBox()
        self.end.addItems(["Celcius","Fahrenheit","Kelvin","Reamur"])
        layout.addWidget(self.end)

        #the button
        self.buttons = QPushButton("Convert")
        self.buttons.clicked.connect(self.buttonss)
        layout.addWidget(self.buttons)

    #function for the result button
    def buttonss(self):
        #adding variabel
        text = self.input.text()
        aler = QMessageBox(self)
        aler.setWindowTitle("WARNING")
        aler.setText("Insert A NUMBER")
        #making the condition for number only
        if not text.strip().replace('.', '', 1).isdigit():
            aler.exec()
        else :
            self.value = float(text)
            self.hasils()
            
    #working the logic
    def hasils(self):
        #bringing the number variabel
        value = self.value
        #celcius
        selsir = 4/5*value
        selsif = (9/5*value)+32
        selsik = value+273.15
        #answer messgs
        selsir1 = QMessageBox()
        selsir1.setText(str(selsir))
        selsif1 = QMessageBox()
        selsif1.setText(str(selsif))
        selsik1 = QMessageBox()
        selsik1.setText(str(selsik))

        #reamur
        reamuc = 5/4*value
        reamuf = (9/4*value)+32
        reamuk = (5/4*value)+273.15
        #answer messgs
        reamuc1 = QMessageBox()
        reamuc1.setText(str(reamuc))
        reamuf1 = QMessageBox()
        reamuf1.setText(str(reamuf))
        reamuk1 = QMessageBox()
        reamuk1.setText(str(reamuk))

        #fahrenhet
        farenhec = 5/9*(value-32)
        farenher = 4/9*(value-32)
        farenhek = 5/9*(value-32)+273.15
        #answer messgs
        farenhec1 = QMessageBox()
        farenhec1.setText(str(farenhec))
        farenher1 = QMessageBox()
        farenher1.setText(str(farenher))
        farenhek1 = QMessageBox()
        farenhek1.setText(str(farenhek))

        #kelvin
        kelpic = value-273.15
        kelpir = 4/5*(value-273.15)
        kelpif = 9/5*(value-273.15)+32
        #answer messgs
        kelpic1 = QMessageBox()
        kelpic1.setText(str(kelpic))
        kelpir1 = QMessageBox()
        kelpir1.setText(str(kelpir))
        kelpif1 = QMessageBox()
        kelpif1.setText(str(kelpif))

        #celcius condition
        if self.chose.currentText() == "Celcius" and self.end.currentText() == "Reamur":
            selsir1.setWindowTitle("C to R")
            selsir1.exec()
        elif self.chose.currentText() == "Celcius" and self.end.currentText() == "Fahrenheit":
            selsif1.setWindowTitle("C to F")
            selsif1.exec()
        elif self.chose.currentText() == "Celcius" and self.end.currentText() == "Kelvin":
            selsik1.setWindowTitle("C to K")
            selsik1.exec()

        #Reamur condition
        elif self.chose.currentText() == "Reamur" and self.end.currentText() == "Celcius":
            reamuc1.setWindowTitle("R to C")
            reamuc1.exec()
        elif self.chose.currentText() == "Reamur" and self.end.currentText() == "Fahrenheit":
            reamuf1.setWindowTitle("R to F")
            reamuf1.exec()
        elif self.chose.currentText() == "Reamur" and self.end.currentText() == "Kelvin":
            reamuk1.setWindowTitle("R to K")
            reamuk1.exec()

        #fahrenheit condition
        elif self.chose.currentText() == "Fahrenheit" and self.end.currentText() == "Celcius":
            farenhec1.setWindowTitle("F to C")
            farenhec1.exec()
        elif self.chose.currentText() == "Fahrenheit" and self.end.currentText() == "Reamur":
            farenher1.setWindowTitle("F to R")
            farenher1.exec()
        elif self.chose.currentText() == "Fahrenheit" and self.end.currentText() == "Kelvin":
            farenhek1.setWindowTitle("F to K")
            farenhek1.exec()

        #Kelvin condition
        elif self.chose.currentText() == "Kelvin" and self.end.currentText() == "Celcius":
            kelpic1.setWindowTitle("K to C")
            kelpic1.exec()
        elif self.chose.currentText() == "Kelvin" and self.end.currentText() == "Fahrenheit":
            kelpif1.setWindowTitle("K to F")
            kelpif1.exec()
        elif self.chose.currentText() == "Kelvin" and self.end.currentText() == "Reamur":
            kelpir1.setWindowTitle("K to R")
            kelpir1.exec()

        #if combobox text is same 
        else :
            lert = QMessageBox()
            lert.setText("Choose a Valid Option")
            lert.setWindowTitle("Error")
            lert.exec()      
        
        
        
        