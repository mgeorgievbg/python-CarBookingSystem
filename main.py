from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QSpacerItem, QSizePolicy
import sys
from reg import *
from BookingPayment import *
from pymongo import MongoClient


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 400)
        MainWindow.setStyleSheet("MainWindow { background-color: #e1e1e1 }")
        MainWindow.setWindowIcon(QtGui.QIcon("py.png"))
        font = QtGui.QFont()
        font.setPointSize(16)
        MainWindow.setFont(font)
        MainWindow.setTabShape(QtWidgets.QTabWidget.TabShape.Rounded)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.frame = QtWidgets.QFrame(parent=self.centralwidget)
        self.frame.setGeometry(QtCore.QRect(10, 0, 581, 81))
        self.frame.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame.setObjectName("frame")

        self.label = QtWidgets.QLabel(parent=self.frame)
        self.label.setGeometry(QtCore.QRect(10, 0, 561, 81))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")

        self.frame_2 = QtWidgets.QFrame(parent=self.centralwidget)
        self.frame_2.setGeometry(QtCore.QRect(9, 89, 581, 251))
        self.frame_2.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame_2.setObjectName("frame_2")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.frame_2)

        # Username
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.label_user = QtWidgets.QLabel("Username:", parent=self.frame_2)
        font = QtGui.QFont(); font.setPointSize(16)
        self.label_user.setFont(font)
        self.horizontalLayout.addWidget(self.label_user)
        self.lineEdit_user = QtWidgets.QLineEdit(parent=self.frame_2)
        font = QtGui.QFont(); font.setPointSize(14)
        self.lineEdit_user.setFont(font)
        self.horizontalLayout.addWidget(self.lineEdit_user)
        self.verticalLayout.addLayout(self.horizontalLayout)

        # Password
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.label_pass = QtWidgets.QLabel("Password:", parent=self.frame_2)
        font = QtGui.QFont(); font.setPointSize(16)
        self.label_pass.setFont(font)
        self.horizontalLayout_2.addWidget(self.label_pass)
        self.lineEdit_pass = QtWidgets.QLineEdit(parent=self.frame_2)
        font = QtGui.QFont(); font.setPointSize(14)
        self.lineEdit_pass.setFont(font)
        self.lineEdit_pass.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.horizontalLayout_2.addWidget(self.lineEdit_pass)
        self.verticalLayout.addLayout(self.horizontalLayout_2)
        
        self.verticalLayout.addStretch()


        # Buttons
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        font_btn = QtGui.QFont(); font_btn.setPointSize(12)

        # --- Common size ---
        button_width = 160
        button_height = 45

        # --- Sign-in (Green) ---
        self.pbtn_signin = QtWidgets.QPushButton("Sign-in", parent=self.frame_2)
        self.pbtn_signin.setFont(font_btn)
        self.pbtn_signin.setFixedSize(button_width, button_height)
        self.pbtn_signin.setStyleSheet("""
            QPushButton {
                background-color: #28a745;       /* green */
                color: white;
                border-radius: 8px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #218838;       /* darker green */
            }
            QPushButton:pressed {
                background-color: #1e7e34;       /* darkest */
            }
        """)
        self.horizontalLayout_3.addWidget(self.pbtn_signin)

        # --- Clear (Yellow) ---
        self.pbtn_clear = QtWidgets.QPushButton("Clear", parent=self.frame_2)
        self.pbtn_clear.setFont(font_btn)
        self.pbtn_clear.setFixedSize(button_width, button_height)
        self.pbtn_clear.setStyleSheet("""
            QPushButton {
                background-color: #ffc107;       /* yellow */
                color: black;
                border-radius: 8px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #e0a800;       /* darker yellow */
            }
            QPushButton:pressed {
                background-color: #c69500;       /* darkest yellow */
            }
        """)
        self.pbtn_clear.clicked.connect(self.clear_fields)
        self.horizontalLayout_3.addWidget(self.pbtn_clear)

        # --- New Registration (Orange) ---
        self.pbtn_registration = QtWidgets.QPushButton("New Registration", parent=self.frame_2)
        self.pbtn_registration.setFont(font_btn)
        self.pbtn_registration.setFixedSize(button_width, button_height)
        self.pbtn_registration.setStyleSheet("""
            QPushButton {
                background-color: #fd7e14;       /* orange */
                color: white;
                border-radius: 8px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #e36b0a;       /* darker orange */
            }
            QPushButton:pressed {
                background-color: #c65a06;       /* darkest orange */
            }
        """)
        self.pbtn_registration.clicked.connect(self.open_registration)
        self.horizontalLayout_3.addWidget(self.pbtn_registration)

        # Center all buttons horizontally and add spacing
        self.horizontalLayout_3.setSpacing(25)
        self.horizontalLayout_3.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout.addLayout(self.horizontalLayout_3)


        # Feedback label
        self.label_result = QtWidgets.QLabel(parent=self.frame_2)
        font = QtGui.QFont(); font.setPointSize(12)
        self.label_result.setFont(font)
        self.verticalLayout.addWidget(self.label_result)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 600, 31))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Connect Sign-in to MongoDB check
        self.pbtn_signin.clicked.connect(self.signin)

    def open_registration(self):
        self.window = QtWidgets.QDialog()
        self.ui = Ui_reg()
        self.ui.setupUi(self.window)
        self.window.exec()

    def clear_fields(self):
        self.lineEdit_user.clear()
        self.lineEdit_pass.clear()

    def open_bookpay(self):
        self.label_result.setText(f"Login successful {self.lineEdit_user.text()}!")
        self.bpwindow = BookingPaymentApp()
        self.bpwindow.show()

    # MongoDB Sign-in function
    def signin(self):
        username = self.lineEdit_user.text().strip()
        password = self.lineEdit_pass.text().strip()

        if not username or not password:
            self.label_result.setText("Please enter username and password.")
            return

        try:
            # Connect to MongoDB
            client = MongoClient("mongodb://localhost:27017/")
            db = client["ci"]  # Database name same as before
            users_collection = db["users"]

            # Find matching user
            user = users_collection.find_one({"username": username, "password": password})

            if user:
                self.open_bookpay()
                self.clear_fields()
            else:
                self.label_result.setText("Incorrect username or password.")

        except Exception as e:
            self.label_result.setText(f"MongoDB Error: {e}")

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Login Form"))
        self.label.setText(_translate("MainWindow", "Login Form"))


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
