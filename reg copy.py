import mysql.connector as mc
from PyQt6 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        self.Dialog = Dialog
        Dialog.setObjectName("Dialog")
        Dialog.resize(600, 400)
        Dialog.setStyleSheet("Dialog {\n"
"background-color: grey\n"
"}")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(Dialog)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.frame = QtWidgets.QFrame(parent=Dialog)
        self.frame.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.frame.setObjectName("frame")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout.setObjectName("verticalLayout")
        self.label = QtWidgets.QLabel(parent=self.frame)
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(False)
        self.label.setFont(font)
        self.label.setLayoutDirection(QtCore.Qt.LayoutDirection.LeftToRight)
        self.label.setAutoFillBackground(False)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")
        self.verticalLayout.addWidget(self.label)
        self.verticalLayout_2.addWidget(self.frame)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.lbl_new_user = QtWidgets.QLabel(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(16)
        self.lbl_new_user.setFont(font)
        self.lbl_new_user.setObjectName("lbl_new_user")
        self.horizontalLayout.addWidget(self.lbl_new_user)
        self.lnd_new_user = QtWidgets.QLineEdit(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(16)
        self.lnd_new_user.setFont(font)
        self.lnd_new_user.setObjectName("lnd_new_user")
        self.horizontalLayout.addWidget(self.lnd_new_user)
        self.verticalLayout_2.addLayout(self.horizontalLayout)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.lbl_new_pass = QtWidgets.QLabel(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(16)
        self.lbl_new_pass.setFont(font)
        self.lbl_new_pass.setObjectName("lbl_new_pass")
        self.horizontalLayout_2.addWidget(self.lbl_new_pass)
        self.lnd_new_pass = QtWidgets.QLineEdit(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(16)
        self.lnd_new_pass.setFont(font)
        self.lnd_new_pass.setObjectName("lnd_new_pass")
        self.horizontalLayout_2.addWidget(self.lnd_new_pass)
        self.verticalLayout_2.addLayout(self.horizontalLayout_2)
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.lbl_new_email = QtWidgets.QLabel(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(16)
        self.lbl_new_email.setFont(font)
        self.lbl_new_email.setObjectName("lbl_new_email")
        self.horizontalLayout_5.addWidget(self.lbl_new_email)
        self.lnd_new_email = QtWidgets.QLineEdit(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(16)
        self.lnd_new_email.setFont(font)
        self.lnd_new_email.setObjectName("lnd_new_email")
        self.horizontalLayout_5.addWidget(self.lnd_new_email)
        self.verticalLayout_2.addLayout(self.horizontalLayout_5)
        spacerItem = QtWidgets.QSpacerItem(20, 100, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout_2.addItem(spacerItem)
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.pbtn_new_register = QtWidgets.QPushButton(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pbtn_new_register.setFont(font)
        self.pbtn_new_register.setObjectName("pbtn_new_register")
        self.pbtn_new_register.clicked.connect(self.isert_data)
        self.horizontalLayout_3.addWidget(self.pbtn_new_register)
        self.pbtn_new_clear = QtWidgets.QPushButton(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pbtn_new_clear.setFont(font)
        self.pbtn_new_clear.setObjectName("pbtn_new_clear")
        self.pbtn_new_clear.clicked.connect(self.clear_fields)
        self.horizontalLayout_3.addWidget(self.pbtn_new_clear)
        self.pbtn_new_back = QtWidgets.QPushButton(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pbtn_new_back.setFont(font)
        self.pbtn_new_back.setObjectName("pbtn_new_back")
        self.pbtn_new_back.clicked.connect(self.close_reg)
        self.horizontalLayout_3.addWidget(self.pbtn_new_back)
        self.verticalLayout_2.addLayout(self.horizontalLayout_3)

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def clear_fields(self):
        self.lnd_new_user.clear()
        self.lnd_new_pass.clear()
        self.lnd_new_email.clear()

    def close_reg(self):
        self.Dialog.hide()

    def isert_data(self):
        username = self.lnd_new_user.text()
        password = self.lnd_new_pass.text()
        email = self.lnd_new_email.text()

        query = "INSERT INTO users (username, password, email) VALUES (%s, %s, %s)"
        values = (username, password, email)

        try:
            mydb = mc.connect(
                host="localhost",
                user='root',
                password="Mg@20205151",  # Replace with your MySQL root password
                database="ci"  # Database name
            )
            cursor = mydb.cursor()
            cursor.execute(query, values)
            mydb.commit()
            
        except mc.Error as err:
            self.label_result.setText(f"Error: {err}")
        finally:
            if mydb.is_connected():
                cursor.close()
                mydb.close() 

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Registration Form", "Regostration Form"))
        self.label.setText(_translate("Dialog", "New User Registration"))
        self.lbl_new_user.setText(_translate("Dialog", "Username:"))
        self.lbl_new_pass.setText(_translate("Dialog", "Password:"))
        self.lbl_new_email.setText(_translate("Dialog", "Email: "))
        self.pbtn_new_register.setText(_translate("Dialog", "Register"))
        self.pbtn_new_clear.setText(_translate("Dialog", "Clear"))
        self.pbtn_new_back.setText(_translate("Dialog", "Back"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec())
