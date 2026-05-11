# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'registration.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(600, 400)
        Dialog.setStyleSheet(u"Dialog {\n"
"background-color: grey\n"
"}")
        self.verticalLayout_2 = QVBoxLayout(Dialog)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.frame = QFrame(Dialog)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(16)
        font.setBold(False)
        self.label.setFont(font)
        self.label.setLayoutDirection(Qt.LeftToRight)
        self.label.setAutoFillBackground(False)
        self.label.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label)


        self.verticalLayout_2.addWidget(self.frame)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.lbl_new_user = QLabel(Dialog)
        self.lbl_new_user.setObjectName(u"lbl_new_user")
        font1 = QFont()
        font1.setPointSize(16)
        self.lbl_new_user.setFont(font1)

        self.horizontalLayout.addWidget(self.lbl_new_user)

        self.lnd_new_user = QLineEdit(Dialog)
        self.lnd_new_user.setObjectName(u"lnd_new_user")
        self.lnd_new_user.setFont(font1)

        self.horizontalLayout.addWidget(self.lnd_new_user)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.lbl_new_pass = QLabel(Dialog)
        self.lbl_new_pass.setObjectName(u"lbl_new_pass")
        self.lbl_new_pass.setFont(font1)

        self.horizontalLayout_2.addWidget(self.lbl_new_pass)

        self.lnd_new_pass = QLineEdit(Dialog)
        self.lnd_new_pass.setObjectName(u"lnd_new_pass")
        self.lnd_new_pass.setFont(font1)

        self.horizontalLayout_2.addWidget(self.lnd_new_pass)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.lbl_new_email = QLabel(Dialog)
        self.lbl_new_email.setObjectName(u"lbl_new_email")
        self.lbl_new_email.setFont(font1)

        self.horizontalLayout_5.addWidget(self.lbl_new_email)

        self.lnd_new_email = QLineEdit(Dialog)
        self.lnd_new_email.setObjectName(u"lnd_new_email")
        self.lnd_new_email.setFont(font1)

        self.horizontalLayout_5.addWidget(self.lnd_new_email)


        self.verticalLayout_2.addLayout(self.horizontalLayout_5)

        self.verticalSpacer = QSpacerItem(20, 100, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.pbtn_new_register = QPushButton(Dialog)
        self.pbtn_new_register.setObjectName(u"pbtn_new_register")
        font2 = QFont()
        font2.setPointSize(14)
        self.pbtn_new_register.setFont(font2)

        self.horizontalLayout_3.addWidget(self.pbtn_new_register)

        self.pbtn_new_clear = QPushButton(Dialog)
        self.pbtn_new_clear.setObjectName(u"pbtn_new_clear")
        self.pbtn_new_clear.setFont(font2)

        self.horizontalLayout_3.addWidget(self.pbtn_new_clear)

        self.pbtn_new_back = QPushButton(Dialog)
        self.pbtn_new_back.setObjectName(u"pbtn_new_back")
        self.pbtn_new_back.setFont(font2)

        self.horizontalLayout_3.addWidget(self.pbtn_new_back)


        self.verticalLayout_2.addLayout(self.horizontalLayout_3)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"New User Registration", None))
        self.lbl_new_user.setText(QCoreApplication.translate("Dialog", u"Username:", None))
        self.lbl_new_pass.setText(QCoreApplication.translate("Dialog", u"Password:", None))
        self.lbl_new_email.setText(QCoreApplication.translate("Dialog", u"Email: ", None))
        self.pbtn_new_register.setText(QCoreApplication.translate("Dialog", u"Register", None))
        self.pbtn_new_clear.setText(QCoreApplication.translate("Dialog", u"Clear", None))
        self.pbtn_new_back.setText(QCoreApplication.translate("Dialog", u"Back", None))
    # retranslateUi

