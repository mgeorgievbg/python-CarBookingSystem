# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSpacerItem, QStatusBar, QTabWidget,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(600, 400)
        font = QFont()
        font.setPointSize(16)
        MainWindow.setFont(font)
        MainWindow.setStyleSheet(u"MainWindow {\n"
"background-color: #e1e1e1\n"
"}")
        MainWindow.setTabShape(QTabWidget.Rounded)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(10, 0, 581, 81))
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(10, 0, 561, 81))
        font1 = QFont()
        font1.setPointSize(24)
        self.label.setFont(font1)
        self.label.setLayoutDirection(Qt.LeftToRight)
        self.label.setTextFormat(Qt.PlainText)
        self.label.setAlignment(Qt.AlignCenter)
        self.frame_2 = QFrame(self.centralwidget)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setGeometry(QRect(9, 89, 581, 251))
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.frame_2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_user = QLabel(self.frame_2)
        self.label_user.setObjectName(u"label_user")
        self.label_user.setFont(font)

        self.horizontalLayout.addWidget(self.label_user)

        self.lineEdit_user = QLineEdit(self.frame_2)
        self.lineEdit_user.setObjectName(u"lineEdit_user")
        font2 = QFont()
        font2.setPointSize(14)
        self.lineEdit_user.setFont(font2)

        self.horizontalLayout.addWidget(self.lineEdit_user)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_pass = QLabel(self.frame_2)
        self.label_pass.setObjectName(u"label_pass")
        self.label_pass.setFont(font)

        self.horizontalLayout_2.addWidget(self.label_pass)

        self.lineEdit_pass = QLineEdit(self.frame_2)
        self.lineEdit_pass.setObjectName(u"lineEdit_pass")
        self.lineEdit_pass.setFont(font2)
        self.lineEdit_pass.setEchoMode(QLineEdit.Password)

        self.horizontalLayout_2.addWidget(self.lineEdit_pass)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.pbtn_signin = QPushButton(self.frame_2)
        self.pbtn_signin.setObjectName(u"pbtn_signin")
        font3 = QFont()
        font3.setPointSize(12)
        self.pbtn_signin.setFont(font3)

        self.horizontalLayout_3.addWidget(self.pbtn_signin)

        self.pbtn_signin_3 = QPushButton(self.frame_2)
        self.pbtn_signin_3.setObjectName(u"pbtn_signin_3")
        self.pbtn_signin_3.setFont(font3)

        self.horizontalLayout_3.addWidget(self.pbtn_signin_3)

        self.pbtn_signin_2 = QPushButton(self.frame_2)
        self.pbtn_signin_2.setObjectName(u"pbtn_signin_2")
        self.pbtn_signin_2.setFont(font3)

        self.horizontalLayout_3.addWidget(self.pbtn_signin_2)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 600, 23))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Login Form", None))
        self.label_user.setText(QCoreApplication.translate("MainWindow", u"Username:", None))
        self.lineEdit_user.setText("")
        self.label_pass.setText(QCoreApplication.translate("MainWindow", u"Password:", None))
        self.lineEdit_pass.setText("")
        self.pbtn_signin.setText(QCoreApplication.translate("MainWindow", u"Sign-in", None))
        self.pbtn_signin_3.setText(QCoreApplication.translate("MainWindow", u"Clear", None))
        self.pbtn_signin_2.setText(QCoreApplication.translate("MainWindow", u"New Registration", None))
    # retranslateUi

