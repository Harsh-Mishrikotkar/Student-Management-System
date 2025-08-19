from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QGridLayout, \
     QLineEdit, QPushButton, QMainWindow, QTableWidget, QTableWidgetItem, QDialog, \
     QVBoxLayout, QComboBox, QToolBar, QStatusBar, QMessageBox
from PyQt6.QtGui import QAction, QIcon
import sys
import sqlite3

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Management System")

        fileMenuItem = self.menuBar().addMenu("&File")
        helpMenuItem = self.menuBar().addMenu("&Help")

        addStudentAction = QAction("Add Student", self)
        fileMenuItem.addAction(addStudentAction)

        aboutAction = QAction("About", self)
        helpMenuItem.addAction(aboutAction)

app = QApplication(sys.argv)
mainWindow = MainWindow()
mainWindow.show()
sys.exit(app.exec())