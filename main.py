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
        addStudentAction.triggered.connect(self.insert)
        fileMenuItem.addAction(addStudentAction)

        aboutAction = QAction("About", self)
        helpMenuItem.addAction(aboutAction)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Course", "Mobile"])
        self.table.verticalHeader().setVisible(False)
        self.setCentralWidget(self.table)

    def LoadTable(self):
        connection = sqlite3.connect("database.db")
        result = connection.execute("SELECT * FROM students")
        self.table.setRowCount(0)
        for rowNumber, rowData in enumerate(result):
            self.table.insertRow(rowNumber)
            for columnNumber, data in enumerate(rowData):
                self.table.setItem(rowNumber, columnNumber, QTableWidgetItem(str(data)))
        connection.close()

    def insert(self):
        dialog = insertDialog(self)
        dialog.exec()

class insertDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Student data")
        self.setFixedWidth(300)
        self.setFixedHeight(300)

        layout = QVBoxLayout()

        self.studentName = QLineEdit()
        self.studentName.setPlaceholderText("Enter Student Name")
        layout.addWidget(self.studentName)
        
        self.courseName = QComboBox()
        courses = ["Biology", "Math", "Astronomy", "Physics"]
        self.courseName.addItems(courses)
        layout.addWidget(self.courseName)

        self.mobileNumber = QLineEdit()
        self.mobileNumber.setPlaceholderText("Enter Mobile Number")
        layout.addWidget(self.mobileNumber)

        button = QPushButton("Submit")
        button.clicked.connect(self.addStudent)
        layout.addWidget(button)

        self.setLayout(layout)

    def addStudent(self):
        name = self.studentName.text()
        course = self.courseName.itemText(self.courseName.currentIndex())
        mobile = self.mobileNumber.text()
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        cursor.execute("INSERT INTO students (name, course, mobile) VALUES (?, ?, ?)",
                       (name, course, mobile))
        connection.commit()
        cursor.close()
        connection.close()
        mainWindow.LoadTable()

app = QApplication(sys.argv)
mainWindow = MainWindow()
mainWindow.show()
mainWindow.LoadTable()
sys.exit(app.exec())