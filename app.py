from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import QSize, Qt
import sys
import rectpack

class App():

    def __init__(self):
        # initialisation
        self.app = QApplication(sys.argv)
        self.window = QWidget()
        self.window.setWindowTitle("OptiCut")
        self.window.resize(800, 600)
        self.window.show()
        
