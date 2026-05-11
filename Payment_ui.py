# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Payment.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(640, 480)
        self.verticalLayout = QVBoxLayout(Dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.lbl_payment = QLabel(Dialog)
        self.lbl_payment.setObjectName(u"lbl_payment")
        font = QFont()
        font.setPointSize(24)
        font.setBold(True)
        self.lbl_payment.setFont(font)
        self.lbl_payment.setLayoutDirection(Qt.LeftToRight)
        self.lbl_payment.setLineWidth(1)
        self.lbl_payment.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.lbl_payment)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.lbl_cardnumber = QLabel(Dialog)
        self.lbl_cardnumber.setObjectName(u"lbl_cardnumber")
        font1 = QFont()
        font1.setPointSize(16)
        self.lbl_cardnumber.setFont(font1)

        self.horizontalLayout.addWidget(self.lbl_cardnumber)

        self.lnd_cardnumber = QLineEdit(Dialog)
        self.lnd_cardnumber.setObjectName(u"lnd_cardnumber")
        font2 = QFont()
        font2.setPointSize(14)
        self.lnd_cardnumber.setFont(font2)

        self.horizontalLayout.addWidget(self.lnd_cardnumber)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.lbl_expiredate = QLabel(Dialog)
        self.lbl_expiredate.setObjectName(u"lbl_expiredate")
        self.lbl_expiredate.setFont(font1)

        self.horizontalLayout_2.addWidget(self.lbl_expiredate)

        self.lnd_expiredate = QLineEdit(Dialog)
        self.lnd_expiredate.setObjectName(u"lnd_expiredate")
        self.lnd_expiredate.setFont(font2)

        self.horizontalLayout_2.addWidget(self.lnd_expiredate)

        self.lbl_ecc = QLabel(Dialog)
        self.lbl_ecc.setObjectName(u"lbl_ecc")
        self.lbl_ecc.setFont(font1)

        self.horizontalLayout_2.addWidget(self.lbl_ecc)

        self.lnd_ecc = QLineEdit(Dialog)
        self.lnd_ecc.setObjectName(u"lnd_ecc")
        self.lnd_ecc.setFont(font2)

        self.horizontalLayout_2.addWidget(self.lnd_ecc)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.lbl_cardholder = QLabel(Dialog)
        self.lbl_cardholder.setObjectName(u"lbl_cardholder")
        self.lbl_cardholder.setFont(font1)

        self.horizontalLayout_3.addWidget(self.lbl_cardholder)

        self.lnd_cardnumber_2 = QLineEdit(Dialog)
        self.lnd_cardnumber_2.setObjectName(u"lnd_cardnumber_2")
        self.lnd_cardnumber_2.setFont(font2)

        self.horizontalLayout_3.addWidget(self.lnd_cardnumber_2)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pbtn_exit = QPushButton(Dialog)
        self.pbtn_exit.setObjectName(u"pbtn_exit")
        self.pbtn_exit.setFont(font2)
        self.pbtn_exit.setAutoFillBackground(False)
        self.pbtn_exit.setStyleSheet(u"QPushButton\n"
"{\n"
"background-color: red\n"
"}")

        self.horizontalLayout_4.addWidget(self.pbtn_exit)

        self.horizontalSpacer = QSpacerItem(200, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer)

        self.pushButton = QPushButton(Dialog)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setFont(font2)

        self.horizontalLayout_4.addWidget(self.pushButton)

        self.pbtn_pay = QPushButton(Dialog)
        self.pbtn_pay.setObjectName(u"pbtn_pay")
        self.pbtn_pay.setFont(font2)
        self.pbtn_pay.setStyleSheet(u"QPushButton\n"
"{\n"
"background-color: green\n"
"}")

        self.horizontalLayout_4.addWidget(self.pbtn_pay)


        self.verticalLayout.addLayout(self.horizontalLayout_4)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.lbl_payment.setText(QCoreApplication.translate("Dialog", u"Payment", None))
        self.lbl_cardnumber.setText(QCoreApplication.translate("Dialog", u"Card Number:", None))
        self.lbl_expiredate.setText(QCoreApplication.translate("Dialog", u"Expire Date", None))
        self.lbl_ecc.setText(QCoreApplication.translate("Dialog", u"ECC code:", None))
        self.lbl_cardholder.setText(QCoreApplication.translate("Dialog", u"Card Holder Name:", None))
        self.pbtn_exit.setText(QCoreApplication.translate("Dialog", u"Exit", None))
        self.pushButton.setText(QCoreApplication.translate("Dialog", u"Clear", None))
        self.pbtn_pay.setText(QCoreApplication.translate("Dialog", u"Pay", None))
    # retranslateUi

