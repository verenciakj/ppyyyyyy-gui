# app.py
# Folder Name adalah : (Week 18-1 Dialog)
# QInput Dialog
# File Name For Widget : InputDialog.py
import sys
from PyQt6.QtWidgets import QApplication

from InputDialog import InputDialog

app = QApplication(sys.argv)
dialog = InputDialog()
dialog.show()
app.exec()