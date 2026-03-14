from PyQt6.QtWidgets import QApplication
import sys
from mainpage import firsttab

app=QApplication(sys.argv)
window=firsttab()
window.show()
sys.exit(app.exec())