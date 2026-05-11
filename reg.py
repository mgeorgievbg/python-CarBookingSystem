from PyQt6 import QtCore, QtGui, QtWidgets
from pymongo import MongoClient


class Ui_reg(object):
    def setupUi(self, Dialog):
        self.Dialog = Dialog
        Dialog.setObjectName("Dialog")
        Dialog.resize(600, 400)
        Dialog.setStyleSheet("Dialog { background-color: grey }")

        self.verticalLayout_2 = QtWidgets.QVBoxLayout(Dialog)
        self.frame = QtWidgets.QFrame(parent=Dialog)
        self.verticalLayout = QtWidgets.QVBoxLayout(self.frame)

        self.label = QtWidgets.QLabel(parent=self.frame)
        font = QtGui.QFont()
        font.setPointSize(16)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout.addWidget(self.label)
        self.verticalLayout_2.addWidget(self.frame)

        # Username
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.lbl_new_user = QtWidgets.QLabel("Username:", parent=Dialog)
        font = QtGui.QFont(); font.setPointSize(16)
        self.lbl_new_user.setFont(font)
        self.horizontalLayout.addWidget(self.lbl_new_user)
        self.lnd_new_user = QtWidgets.QLineEdit(parent=Dialog)
        self.lnd_new_user.setFont(font)
        self.horizontalLayout.addWidget(self.lnd_new_user)
        self.verticalLayout_2.addLayout(self.horizontalLayout)

        # Password
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.lbl_new_pass = QtWidgets.QLabel("Password:", parent=Dialog)
        self.lbl_new_pass.setFont(font)
        self.horizontalLayout_2.addWidget(self.lbl_new_pass)
        self.lnd_new_pass = QtWidgets.QLineEdit(parent=Dialog)
        self.lnd_new_pass.setFont(font)
        self.lnd_new_pass.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.horizontalLayout_2.addWidget(self.lnd_new_pass)
        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        # Email
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.lbl_new_email = QtWidgets.QLabel("Email:", parent=Dialog)
        self.lbl_new_email.setFont(font)
        self.horizontalLayout_5.addWidget(self.lbl_new_email)
        self.lnd_new_email = QtWidgets.QLineEdit(parent=Dialog)
        self.lnd_new_email.setFont(font)
        self.horizontalLayout_5.addWidget(self.lnd_new_email)
        self.verticalLayout_2.addLayout(self.horizontalLayout_5)

        # Spacer
        spacerItem = QtWidgets.QSpacerItem(20, 100, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout_2.addItem(spacerItem)

        # Buttons
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        font_btn = QtGui.QFont(); font_btn.setPointSize(14)

        # Common size for all buttons
        button_width = 150
        button_height = 45

        # --- Register (Green) ---
        self.pbtn_new_register = QtWidgets.QPushButton("Register", parent=Dialog)
        self.pbtn_new_register.setFont(font_btn)
        self.pbtn_new_register.setFixedSize(button_width, button_height)
        self.pbtn_new_register.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                border-radius: 8px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """)
        self.pbtn_new_register.clicked.connect(self.insert_data)
        self.horizontalLayout_3.addWidget(self.pbtn_new_register)

        # --- Clear (Yellow) ---
        self.pbtn_new_clear = QtWidgets.QPushButton("Clear", parent=Dialog)
        self.pbtn_new_clear.setFont(font_btn)
        self.pbtn_new_clear.setFixedSize(button_width, button_height)
        self.pbtn_new_clear.setStyleSheet("""
            QPushButton {
                background-color: #ffc107;
                color: black;
                border-radius: 8px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #e0a800;
            }
            QPushButton:pressed {
                background-color: #c69500;
            }
        """)
        self.pbtn_new_clear.clicked.connect(self.clear_fields)
        self.horizontalLayout_3.addWidget(self.pbtn_new_clear)

        # --- Back (Red) ---
        self.pbtn_new_back = QtWidgets.QPushButton("Back", parent=Dialog)
        self.pbtn_new_back.setFont(font_btn)
        self.pbtn_new_back.setFixedSize(button_width, button_height)
        self.pbtn_new_back.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border-radius: 8px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
            QPushButton:pressed {
                background-color: #bd2130;
            }
        """)
        self.pbtn_new_back.clicked.connect(self.close_reg)
        self.horizontalLayout_3.addWidget(self.pbtn_new_back)

        # Center all buttons horizontally with spacing
        self.horizontalLayout_3.setSpacing(20)
        self.horizontalLayout_3.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout_2.addLayout(self.horizontalLayout_3)


        # Result feedback label
        self.label_result = QtWidgets.QLabel(parent=Dialog)
        font_info = QtGui.QFont(); font_info.setPointSize(12)
        self.label_result.setFont(font_info)
        self.label_result.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout_2.addWidget(self.label_result)

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def clear_fields(self):
        self.lnd_new_user.clear()
        self.lnd_new_pass.clear()
        self.lnd_new_email.clear()

    def close_reg(self):
        self.Dialog.hide()

    # MongoDB Insert Function
    def insert_data(self):
        username = self.lnd_new_user.text().strip()
        password = self.lnd_new_pass.text().strip()
        email = self.lnd_new_email.text().strip()

        if not username or not password or not email:
            self.label_result.setText("Please fill in all fields.")
            return

        try:
            # Connect to MongoDB
            client = MongoClient("mongodb://localhost:27017/")
            db = client["ci"]
            users_collection = db["users"]

            # Check if username already exists
            existing_user = users_collection.find_one({"username": username})
            if existing_user:
                self.label_result.setText("Username already exists. Choose another.")
                return

            # Insert new user document
            users_collection.insert_one({
                "username": username,
                "password": password,  # ⚠️ Plain text for now — can hash later
                "email": email
            })

            self.label_result.setText("Registration successful!")
            self.clear_fields()

        except Exception as e:
            self.label_result.setText(f"MongoDB Error: {e}")

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Registration Form"))
        self.label.setText(_translate("Dialog", "New User Registration"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_reg()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec())
