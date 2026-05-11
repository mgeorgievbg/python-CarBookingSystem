from PyQt6 import QtCore, QtGui, QtWidgets
from booking import *
from payment import *


class UI_loby(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(500, 380)
        self.verticalLayout = QtWidgets.QVBoxLayout(Dialog)
        self.verticalLayout.setObjectName("verticalLayout")
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.lbl_welcome = QtWidgets.QLabel(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.lbl_welcome.setFont(font)
        self.lbl_welcome.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.lbl_welcome.setObjectName("lbl_welcome")
        self.horizontalLayout.addWidget(self.lbl_welcome)
        self.verticalLayout.addLayout(self.horizontalLayout)
        spacerItem = QtWidgets.QSpacerItem(20, 70, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout.addItem(spacerItem)
        self.pbtn_mbooking = QtWidgets.QPushButton(parent=Dialog)
        self.pbtn_mbooking.setObjectName("pbtn_mbooking")
        self.pbtn_mbooking.clicked.connect(self.make_booking)

        self.verticalLayout.addWidget(self.pbtn_mbooking)
        self.pbtn_mpayment = QtWidgets.QPushButton(parent=Dialog)
        self.pbtn_mpayment.setObjectName("pbtn_mpayment")
        self.pbtn_mpayment.clicked.connect(self.make_payment)

        self.verticalLayout.addWidget(self.pbtn_mpayment)
        spacerItem1 = QtWidgets.QSpacerItem(20, 100, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout.addItem(spacerItem1)
        self.pushButton_4 = QtWidgets.QPushButton(parent=Dialog)
        self.pushButton_4.setObjectName("pushButton_4")
        self.pushButton_4.clicked.connect(Dialog.close)
        self.verticalLayout.addWidget(self.pushButton_4)

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def make_booking(self):
        self.booking_window = CarBookingWidget()
        self.booking_window.show()

    def make_payment(self):
        self.payment_window = PaymentWidget()
        self.payment_window.show()

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Main Menu", "Main Menu"))
        self.lbl_welcome.setText(_translate("Dialog", "Welcome "))
        self.pbtn_mbooking.setText(_translate("Dialog", "Make a Booking"))
        self.pbtn_mpayment.setText(_translate("Dialog", "Make a Payment"))
        self.pushButton_4.setText(_translate("Dialog", "Exit"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = UI_loby()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec())
