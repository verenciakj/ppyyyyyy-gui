# calendar_app.py
from PyQt6.QtWidgets import  QWidget, QCalendarWidget, QVBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import QDate, QProcess

class Calendar(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QCalendarWidget Belajar")

        self.calendar = QCalendarWidget(self)
        self.calendar.setGridVisible(True)
        self.calendar.clicked.connect(self.show_date)

        self.label = QLabel("Tanggal Terpilih: -", self)

        self.today_button = QPushButton("Pilih Hari Ini", self)
        self.today_button.clicked.connect(self.select_today)

        layout = QVBoxLayout()
        layout.addWidget(self.calendar)
        layout.addWidget(self.label)
        layout.addWidget(self.today_button)
        self.setLayout(layout)

    def show_date(self, date):
        selected_date = date.toString("dd-MM-yyyy")
        self.label.setText(f"Tanggal Terpilih: {selected_date}")

    def select_today(self):
        today = QDate.currentDate()
        self.calendar.setSelectedDate(today)
        self.label.setText(f"Tanggal Terpilih: {today.toString('dd-MM-yyyy')}")

    def backToInput(self):
        QProcess.startDetached("python", ["InputDialog.py"])