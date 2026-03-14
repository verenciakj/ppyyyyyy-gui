from PyQt6.QtWidgets import QWidget, QInputDialog, QLabel, QVBoxLayout,QPushButton
from Calendar import Calendar
class InputDialog(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(400, 300)      

        self.label = QLabel("Aplikasi Input Nama",self)
        self.button = QPushButton("Input Nama...", self)
        self.button.clicked.connect(self.getName)

        self.calendarButton = QPushButton("Pilih Tanggal", self)
        self.calendarButton.clicked.connect(self.openCalendar)

        self.layout = QVBoxLayout()
        self.layout.addWidget(self.label)
        self.layout.addWidget(self.button)

        self.setLayout(self.layout)
    def getName(self):
        text, ok = QInputDialog.getText(self, "Input Dialog", "Masukkan Nama Anda :")
        if ok and text != "":
            self.label.setText(text)
        elif ok and text == "":
            self.label.setText("Anda Belum Memasukkan Nama")
    
    def openCalendar(self):
        self.calendarWindow = Calendar()
        self.calendarWindow.show()
        self.close()