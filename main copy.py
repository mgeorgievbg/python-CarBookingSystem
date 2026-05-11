from PyQt6 import QtCore, QtGui, QtWidgets
import sys
from reg import *
from loby import *
import mysql.connector as mc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 400)
        MainWindow.setStyleSheet("MainWindow {\n"
"background-color: #e1e1e1\n"
"}")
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
        self.frame.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.frame.setObjectName("frame")
        self.label = QtWidgets.QLabel(parent=self.frame)
        self.label.setGeometry(QtCore.QRect(10, 0, 561, 81))
        font = QtGui.QFont()
        font.setPointSize(24)

        self.label.setFont(font)
        self.label.setLayoutDirection(QtCore.Qt.LayoutDirection.LeftToRight)
        self.label.setTextFormat(QtCore.Qt.TextFormat.PlainText)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")

        self.frame_2 = QtWidgets.QFrame(parent=self.centralwidget)
        self.frame_2.setGeometry(QtCore.QRect(9, 89, 581, 251))
        self.frame_2.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.frame_2.setObjectName("frame_2")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.frame_2)
        self.verticalLayout.setObjectName("verticalLayout")
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.label_user = QtWidgets.QLabel(parent=self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(16)

        self.label_user.setFont(font)
        self.label_user.setObjectName("label_user")
        self.horizontalLayout.addWidget(self.label_user)
        self.lineEdit_user = QtWidgets.QLineEdit(parent=self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(14)
        self.lineEdit_user.setFont(font)
        self.lineEdit_user.setText("")
        self.lineEdit_user.setObjectName("lineEdit_user")

        self.horizontalLayout.addWidget(self.lineEdit_user)
        self.verticalLayout.addLayout(self.horizontalLayout)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.label_pass = QtWidgets.QLabel(parent=self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(16)
        self.label_pass.setFont(font)
        self.label_pass.setObjectName("label_pass")

        self.horizontalLayout_2.addWidget(self.label_pass)
        self.lineEdit_pass = QtWidgets.QLineEdit(parent=self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(14)

        self.lineEdit_pass.setFont(font)
        self.lineEdit_pass.setText("")
        self.lineEdit_pass.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.lineEdit_pass.setObjectName("lineEdit_pass")
        self.horizontalLayout_2.addWidget(self.lineEdit_pass)
        self.verticalLayout.addLayout(self.horizontalLayout_2)
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")

        self.pbtn_signin = QtWidgets.QPushButton(parent=self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.pbtn_signin.setFont(font)
        self.pbtn_signin.setObjectName("pbtn_signin")
        self.horizontalLayout_3.addWidget(self.pbtn_signin)

        self.pbtn_clear = QtWidgets.QPushButton(parent=self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.pbtn_clear.setFont(font)
        self.pbtn_clear.setObjectName("pbtn_clear")
        self.horizontalLayout_3.addWidget(self.pbtn_clear)
        self.pbtn_clear.clicked.connect(self.clear_fields)

        self.pbtn_registration = QtWidgets.QPushButton(parent=self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.pbtn_registration.setFont(font)
        self.pbtn_registration.setObjectName("pbtn_registration")
        self.pbtn_registration.clicked.connect(self.open_registration)
        
        self.horizontalLayout_3.addWidget(self.pbtn_registration)
        self.verticalLayout.addLayout(self.horizontalLayout_3)

        # Add result label for login feedback
        self.label_result = QtWidgets.QLabel(parent=self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_result.setFont(font)
        self.label_result.setObjectName("label_result")
        self.verticalLayout.addWidget(self.label_result)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 600, 31))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        # Connect sign-in button
        self.pbtn_signin.clicked.connect(self.signin)

    def open_registration(self):
        self.window = QtWidgets.QDialog()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self.window)
        self.window.exec()

    def clear_fields(self):
        self.lineEdit_user.clear()
        self.lineEdit_pass.clear() 

    def mainWidget(self):
            # Example: show a message or open a new window after login
            self.label_result.setText(f"Login successful {self.lineEdit_user.text()}!")
            self.loby_window = QtWidgets.QDialog()
            self.loby_ui = Ui_Dialog()
            self.loby_ui.setupUi(self.loby_window)
            self.loby_window.exec()


             

    def signin(self):
        try:     
            username = self.lineEdit_user.text()
            password = self.lineEdit_pass.text()
            mydb = mc.connect(
                host="localhost",
                user="root",
                password="Mg@20205151",
                database="ci"
            )
            mycursor = mydb.cursor()
            # Use parameterized query to prevent SQL injection
            query = "SELECT username, password FROM users WHERE username = %s AND password = %s"
            mycursor.execute(query, (username, password))
            result = mycursor.fetchone()
            if result is None:
                self.label_result.setText("Incorrect username or password")
            else:                
                self.mainWidget()
        except mc.Error as e:
            self.label_result.setText(f"Error: {e}")


        
       
    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label.setText(_translate("MainWindow", "Login Form"))
        self.label_user.setText(_translate("MainWindow", "Username:"))
        self.label_pass.setText(_translate("MainWindow", "Password:"))
        self.pbtn_signin.setText(_translate("MainWindow", "Sign-in"))
        self.pbtn_clear.setText(_translate("MainWindow", "Clear"))
        self.pbtn_registration.setText(_translate("MainWindow", "New Registration"))
    
    


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
