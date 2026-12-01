# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_calibrator.ui'
##
## Created by: Qt User Interface Compiler version 6.x
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (
    QCoreApplication,
    QMetaObject,
    QRect,
    QSize,
    Qt,
)
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QGroupBox,
    QLabel,
    QLineEdit,
    QMenu,
    QMenuBar,
    QProgressBar,
    QPushButton,
    QRadioButton,
    QSpinBox,
    QStatusBar,
    QWidget,
)


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName("MainWindow")
        MainWindow.resize(680, 640)
        MainWindow.setMaximumSize(QSize(680, 640))

        self.actionRegister = QAction(MainWindow)
        self.actionRegister.setObjectName("actionRegister")
        self.actionAbout = QAction(MainWindow)
        self.actionAbout.setObjectName("actionAbout")

        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.gbPasswd = QGroupBox(self.centralwidget)
        self.gbPasswd.setObjectName("gbPasswd")
        self.gbPasswd.setGeometry(QRect(10, 20, 241, 81))
        self.lblPass3File1_2 = QLabel(self.gbPasswd)
        self.lblPass3File1_2.setObjectName("lblPass3File1_2")
        self.lblPass3File1_2.setGeometry(QRect(180, 20, 41, 16))
        self.lblPass3File1_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblPass2File1_2 = QLabel(self.gbPasswd)
        self.lblPass2File1_2.setObjectName("lblPass2File1_2")
        self.lblPass2File1_2.setGeometry(QRect(100, 20, 41, 16))
        self.lblPass2File1_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblPass1File1_2 = QLabel(self.gbPasswd)
        self.lblPass1File1_2.setObjectName("lblPass1File1_2")
        self.lblPass1File1_2.setGeometry(QRect(20, 20, 41, 16))
        self.lblPass1File1_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.spPasswd1 = QSpinBox(self.gbPasswd)
        self.spPasswd1.setObjectName("spPasswd1")
        self.spPasswd1.setGeometry(QRect(10, 40, 61, 22))
        self.spPasswd1.setValue(1)
        self.spPasswd2 = QSpinBox(self.gbPasswd)
        self.spPasswd2.setObjectName("spPasswd2")
        self.spPasswd2.setGeometry(QRect(90, 40, 61, 22))
        self.spPasswd2.setValue(1)
        self.spPasswd3 = QSpinBox(self.gbPasswd)
        self.spPasswd3.setObjectName("spPasswd3")
        self.spPasswd3.setGeometry(QRect(170, 40, 61, 22))
        self.spPasswd3.setValue(1)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName("groupBox")
        self.groupBox.setGeometry(QRect(10, 110, 241, 401))

        self.gbCowMachine4_3 = QGroupBox(self.groupBox)
        self.gbCowMachine4_3.setObjectName("gbCowMachine4_3")
        self.gbCowMachine4_3.setGeometry(QRect(10, 50, 221, 71))
        self.lblCowFatLow = QLabel(self.gbCowMachine4_3)
        self.lblCowFatLow.setObjectName("lblCowFatLow")
        self.lblCowFatLow.setGeometry(QRect(20, 20, 71, 16))
        self.lblCowFatLow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblCowSNFLow = QLabel(self.gbCowMachine4_3)
        self.lblCowSNFLow.setObjectName("lblCowSNFLow")
        self.lblCowSNFLow.setGeometry(QRect(130, 20, 71, 16))
        self.lblCowSNFLow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leCowSNFLow = QLineEdit(self.gbCowMachine4_3)
        self.leCowSNFLow.setObjectName("leCowSNFLow")
        self.leCowSNFLow.setGeometry(QRect(130, 40, 71, 22))
        self.leCowSNFLow.setMaxLength(5)
        self.leCowSNFLow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leCowFatLow = QLineEdit(self.gbCowMachine4_3)
        self.leCowFatLow.setObjectName("leCowFatLow")
        self.leCowFatLow.setGeometry(QRect(20, 40, 71, 22))
        self.leCowFatLow.setMaxLength(5)
        self.leCowFatLow.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gbCowMachine4_2 = QGroupBox(self.groupBox)
        self.gbCowMachine4_2.setObjectName("gbCowMachine4_2")
        self.gbCowMachine4_2.setGeometry(QRect(10, 230, 221, 71))
        self.lblBuffaloFatLow = QLabel(self.gbCowMachine4_2)
        self.lblBuffaloFatLow.setObjectName("lblBuffaloFatLow")
        self.lblBuffaloFatLow.setGeometry(QRect(20, 20, 71, 16))
        self.lblBuffaloFatLow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblBuffaloSNFLow = QLabel(self.gbCowMachine4_2)
        self.lblBuffaloSNFLow.setObjectName("lblBuffaloSNFLow")
        self.lblBuffaloSNFLow.setGeometry(QRect(130, 20, 71, 16))
        self.lblBuffaloSNFLow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leBuffaloSNFLow = QLineEdit(self.gbCowMachine4_2)
        self.leBuffaloSNFLow.setObjectName("leBuffaloSNFLow")
        self.leBuffaloSNFLow.setGeometry(QRect(130, 40, 71, 22))
        self.leBuffaloSNFLow.setMaxLength(5)
        self.leBuffaloSNFLow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leBuffaloFatLow = QLineEdit(self.gbCowMachine4_2)
        self.leBuffaloFatLow.setObjectName("leBuffaloFatLow")
        self.leBuffaloFatLow.setGeometry(QRect(20, 40, 71, 22))
        self.leBuffaloFatLow.setMaxLength(5)
        self.leBuffaloFatLow.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.cbLockSamples = QCheckBox(self.groupBox)
        self.cbLockSamples.setObjectName("cbLockSamples")
        self.cbLockSamples.setGeometry(QRect(10, 20, 51, 20))

        self.groupBox_2 = QGroupBox(self.groupBox)
        self.groupBox_2.setObjectName("groupBox_2")
        self.groupBox_2.setGeometry(QRect(10, 140, 221, 71))
        self.lblCowSNFHigh = QLabel(self.groupBox_2)
        self.lblCowSNFHigh.setObjectName("lblCowSNFHigh")
        self.lblCowSNFHigh.setGeometry(QRect(130, 20, 71, 16))
        self.lblCowSNFHigh.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leCowFatHigh = QLineEdit(self.groupBox_2)
        self.leCowFatHigh.setObjectName("leCowFatHigh")
        self.leCowFatHigh.setGeometry(QRect(20, 40, 71, 22))
        self.leCowFatHigh.setMaxLength(5)
        self.leCowFatHigh.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblCowFatHigh = QLabel(self.groupBox_2)
        self.lblCowFatHigh.setObjectName("lblCowFatHigh")
        self.lblCowFatHigh.setGeometry(QRect(20, 20, 71, 16))
        self.lblCowFatHigh.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leCowSNFHigh = QLineEdit(self.groupBox_2)
        self.leCowSNFHigh.setObjectName("leCowSNFHigh")
        self.leCowSNFHigh.setGeometry(QRect(130, 40, 71, 22))
        self.leCowSNFHigh.setMaxLength(5)
        self.leCowSNFHigh.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.groupBox_5 = QGroupBox(self.groupBox)
        self.groupBox_5.setObjectName("groupBox_5")
        self.groupBox_5.setGeometry(QRect(10, 320, 221, 71))
        self.lblBuffaloFatHigh = QLabel(self.groupBox_5)
        self.lblBuffaloFatHigh.setObjectName("lblBuffaloFatHigh")
        self.lblBuffaloFatHigh.setGeometry(QRect(20, 20, 71, 16))
        self.lblBuffaloFatHigh.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblBuffaloSNFHigh = QLabel(self.groupBox_5)
        self.lblBuffaloSNFHigh.setObjectName("lblBuffaloSNFHigh")
        self.lblBuffaloSNFHigh.setGeometry(QRect(130, 20, 71, 16))
        self.lblBuffaloSNFHigh.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leBuffaloFatHigh = QLineEdit(self.groupBox_5)
        self.leBuffaloFatHigh.setObjectName("leBuffaloFatHigh")
        self.leBuffaloFatHigh.setGeometry(QRect(20, 40, 71, 22))
        self.leBuffaloFatHigh.setMaxLength(5)
        self.leBuffaloFatHigh.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leBuffaloSNFHigh = QLineEdit(self.groupBox_5)
        self.leBuffaloSNFHigh.setObjectName("leBuffaloSNFHigh")
        self.leBuffaloSNFHigh.setGeometry(QRect(130, 40, 71, 22))
        self.leBuffaloSNFHigh.setMaxLength(5)
        self.leBuffaloSNFHigh.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.groupBox_3 = QGroupBox(self.centralwidget)
        self.groupBox_3.setObjectName("groupBox_3")
        self.groupBox_3.setGeometry(QRect(280, 110, 381, 401))
        self.rbWaterChannel = QRadioButton(self.groupBox_3)
        self.rbWaterChannel.setObjectName("rbWaterChannel")
        self.rbWaterChannel.setGeometry(QRect(10, 60, 81, 20))
        self.rbWaterChannel.setChecked(True)
        self.rbCowLowChannel = QRadioButton(self.groupBox_3)
        self.rbCowLowChannel.setObjectName("rbCowLowChannel")
        self.rbCowLowChannel.setGeometry(QRect(10, 120, 81, 20))
        self.rbBuffaloLowChannel = QRadioButton(self.groupBox_3)
        self.rbBuffaloLowChannel.setObjectName("rbBuffaloLowChannel")
        self.rbBuffaloLowChannel.setGeometry(QRect(10, 240, 91, 20))
        self.rbCowHighChannel = QRadioButton(self.groupBox_3)
        self.rbCowHighChannel.setObjectName("rbCowHighChannel")
        self.rbCowHighChannel.setGeometry(QRect(10, 180, 81, 20))
        self.rbBuffaloHighChannel = QRadioButton(self.groupBox_3)
        self.rbBuffaloHighChannel.setObjectName("rbBuffaloHighChannel")
        self.rbBuffaloHighChannel.setGeometry(QRect(10, 300, 91, 20))

        self.groupBox_6 = QGroupBox(self.groupBox_3)
        self.groupBox_6.setObjectName("groupBox_6")
        self.groupBox_6.setGeometry(QRect(120, 30, 111, 311))
        self.leWaterReading1 = QLineEdit(self.groupBox_6)
        self.leWaterReading1.setObjectName("leWaterReading1")
        self.leWaterReading1.setGeometry(QRect(20, 30, 71, 22))
        self.leWaterReading1.setMaxLength(5)
        self.leWaterReading1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leCowLowReading1 = QLineEdit(self.groupBox_6)
        self.leCowLowReading1.setObjectName("leCowLowReading1")
        self.leCowLowReading1.setGeometry(QRect(20, 90, 71, 22))
        self.leCowLowReading1.setMaxLength(5)
        self.leCowLowReading1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leCowHighReading1 = QLineEdit(self.groupBox_6)
        self.leCowHighReading1.setObjectName("leCowHighReading1")
        self.leCowHighReading1.setGeometry(QRect(20, 150, 71, 22))
        self.leCowHighReading1.setMaxLength(5)
        self.leCowHighReading1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leBuffaloLowReading1 = QLineEdit(self.groupBox_6)
        self.leBuffaloLowReading1.setObjectName("leBuffaloLowReading1")
        self.leBuffaloLowReading1.setGeometry(QRect(20, 210, 71, 22))
        self.leBuffaloLowReading1.setMaxLength(5)
        self.leBuffaloLowReading1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leBuffaloHighReading1 = QLineEdit(self.groupBox_6)
        self.leBuffaloHighReading1.setObjectName("leBuffaloHighReading1")
        self.leBuffaloHighReading1.setGeometry(QRect(20, 270, 71, 22))
        self.leBuffaloHighReading1.setMaxLength(5)
        self.leBuffaloHighReading1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.groupBox_7 = QGroupBox(self.groupBox_3)
        self.groupBox_7.setObjectName("groupBox_7")
        self.groupBox_7.setGeometry(QRect(249, 30, 111, 311))
        self.leWaterReading2 = QLineEdit(self.groupBox_7)
        self.leWaterReading2.setObjectName("leWaterReading2")
        self.leWaterReading2.setGeometry(QRect(20, 30, 71, 22))
        self.leWaterReading2.setMaxLength(5)
        self.leWaterReading2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leCowLowReading2 = QLineEdit(self.groupBox_7)
        self.leCowLowReading2.setObjectName("leCowLowReading2")
        self.leCowLowReading2.setGeometry(QRect(20, 90, 71, 22))
        self.leCowLowReading2.setMaxLength(5)
        self.leCowLowReading2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leBuffaloLowReading2 = QLineEdit(self.groupBox_7)
        self.leBuffaloLowReading2.setObjectName("leBuffaloLowReading2")
        self.leBuffaloLowReading2.setGeometry(QRect(20, 210, 71, 22))
        self.leBuffaloLowReading2.setMaxLength(5)
        self.leBuffaloLowReading2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leCowHighReading2 = QLineEdit(self.groupBox_7)
        self.leCowHighReading2.setObjectName("leCowHighReading2")
        self.leCowHighReading2.setGeometry(QRect(20, 150, 71, 22))
        self.leCowHighReading2.setMaxLength(5)
        self.leCowHighReading2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.leBuffaloHighReading2 = QLineEdit(self.groupBox_7)
        self.leBuffaloHighReading2.setObjectName("leBuffaloHighReading2")
        self.leBuffaloHighReading2.setGeometry(QRect(20, 270, 71, 22))
        self.leBuffaloHighReading2.setMaxLength(5)
        self.leBuffaloHighReading2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.pbProg1 = QProgressBar(self.groupBox_3)
        self.pbProg1.setObjectName("pbProg1")
        self.pbProg1.setGeometry(QRect(20, 360, 341, 20))
        self.pbProg1.setValue(0)
        self.pbProg1.setTextVisible(False)
        self.cbEnThreeSamples = QCheckBox(self.groupBox_3)
        self.cbEnThreeSamples.setObjectName("cbEnThreeSamples")
        self.cbEnThreeSamples.setGeometry(QRect(10, 20, 101, 20))

        self.groupBox_4 = QGroupBox(self.centralwidget)
        self.groupBox_4.setObjectName("groupBox_4")
        self.groupBox_4.setGeometry(QRect(280, 20, 381, 80))
        self.cbComSelect1 = QComboBox(self.groupBox_4)
        self.cbComSelect1.setObjectName("cbComSelect1")
        self.cbComSelect1.setGeometry(QRect(20, 20, 341, 22))
        self.cbComSelect1.setMaxVisibleItems(5)
        self.pbConnect = QPushButton(self.groupBox_4)
        self.pbConnect.setObjectName("pbConnect")
        self.pbConnect.setGeometry(QRect(170, 50, 191, 24))
        self.cbBaudSelect1 = QComboBox(self.groupBox_4)
        self.cbBaudSelect1.setObjectName("cbBaudSelect1")
        self.cbBaudSelect1.setGeometry(QRect(20, 50, 141, 22))
        self.cbBaudSelect1.setMaxVisibleItems(5)

        self.pbCalcCalibConsts = QPushButton(self.centralwidget)
        self.pbCalcCalibConsts.setObjectName("pbCalcCalibConsts")
        self.pbCalcCalibConsts.setGeometry(QRect(180, 530, 141, 24))
        self.pbWriteCalibConsts = QPushButton(self.centralwidget)
        self.pbWriteCalibConsts.setObjectName("pbWriteCalibConsts")
        self.pbWriteCalibConsts.setGeometry(QRect(350, 530, 141, 24))
        self.pbReadMachineOutput = QPushButton(self.centralwidget)
        self.pbReadMachineOutput.setObjectName("pbReadMachineOutput")
        self.pbReadMachineOutput.setGeometry(QRect(10, 530, 141, 24))
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName("label")
        self.label.setGeometry(QRect(550, 0, 91, 20))
        self.lblLicType = QLabel(self.centralwidget)
        self.lblLicType.setObjectName("lblLicType")
        self.lblLicType.setGeometry(QRect(480, 0, 51, 20))
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName("label_3")
        self.label_3.setGeometry(QRect(410, 0, 71, 20))
        self.lblAvailWrites = QLabel(self.centralwidget)
        self.lblAvailWrites.setObjectName("lblAvailWrites")
        self.lblAvailWrites.setGeometry(QRect(640, 0, 31, 20))
        self.lblCompId = QLabel(self.centralwidget)
        self.lblCompId.setObjectName("lblCompId")
        self.lblCompId.setGeometry(QRect(320, 0, 71, 20))
        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName("label_4")
        self.label_4.setGeometry(QRect(240, 0, 81, 20))
        self.pbDownloadCalibConsts = QPushButton(self.centralwidget)
        self.pbDownloadCalibConsts.setObjectName("pbDownloadCalibConsts")
        self.pbDownloadCalibConsts.setGeometry(QRect(520, 530, 141, 24))

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName("menubar")
        self.menubar.setGeometry(QRect(0, 0, 680, 33))
        self.menuLicense = QMenu(self.menubar)
        self.menuLicense.setObjectName("menuLicense")
        self.menuhelp = QMenu(self.menubar)
        self.menuhelp.setObjectName("menuhelp")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuLicense.menuAction())
        self.menubar.addAction(self.menuhelp.menuAction())
        self.menuLicense.addAction(self.actionRegister)
        self.menuhelp.addAction(self.actionAbout)

        self.retranslateUi(MainWindow)

        self.cbComSelect1.setCurrentIndex(-1)
        self.cbBaudSelect1.setCurrentIndex(-1)

        QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(
            QCoreApplication.translate(
                "MainWindow", "UMASS Single Machine Online Calibrator", None
            )
        )
        self.actionRegister.setText(
            QCoreApplication.translate("MainWindow", "Register", None)
        )
        self.actionAbout.setText(
            QCoreApplication.translate("MainWindow", "About", None)
        )
        self.gbPasswd.setTitle(
            QCoreApplication.translate("MainWindow", "Password", None)
        )
        self.lblPass3File1_2.setText(
            QCoreApplication.translate("MainWindow", "Pass 3", None)
        )
        self.lblPass2File1_2.setText(
            QCoreApplication.translate("MainWindow", "Pass 2", None)
        )
        self.lblPass1File1_2.setText(
            QCoreApplication.translate("MainWindow", "Pass 1", None)
        )
        self.groupBox.setTitle(
            QCoreApplication.translate("MainWindow", "Milk Samples", None)
        )
        self.gbCowMachine4_3.setTitle(
            QCoreApplication.translate("MainWindow", "Cow Low Fat", None)
        )
        self.lblCowFatLow.setText(
            QCoreApplication.translate("MainWindow", "Fat", None)
        )
        self.lblCowSNFLow.setText(
            QCoreApplication.translate("MainWindow", "SNF", None)
        )
        self.leCowSNFLow.setText(
            QCoreApplication.translate("MainWindow", "0.0", None)
        )
        self.leCowFatLow.setText(
            QCoreApplication.translate("MainWindow", "0.0", None)
        )
        self.gbCowMachine4_2.setTitle(
            QCoreApplication.translate("MainWindow", "Buffalo Low Fat", None)
        )
        self.lblBuffaloFatLow.setText(
            QCoreApplication.translate("MainWindow", "Fat", None)
        )
        self.lblBuffaloSNFLow.setText(
            QCoreApplication.translate("MainWindow", " SNF", None)
        )
        self.leBuffaloSNFLow.setText(
            QCoreApplication.translate("MainWindow", "0.0", None)
        )
        self.leBuffaloFatLow.setText(
            QCoreApplication.translate("MainWindow", "0.0", None)
        )
        self.cbLockSamples.setText(
            QCoreApplication.translate("MainWindow", "Lock", None)
        )
        self.groupBox_2.setTitle(
            QCoreApplication.translate("MainWindow", "Cow High Fat", None)
        )
        self.lblCowSNFHigh.setText(
            QCoreApplication.translate("MainWindow", "SNF", None)
        )
        self.leCowFatHigh.setText(
            QCoreApplication.translate("MainWindow", "0.0", None)
        )
        self.lblCowFatHigh.setText(
            QCoreApplication.translate("MainWindow", "Fat", None)
        )
        self.leCowSNFHigh.setText(
            QCoreApplication.translate("MainWindow", "0.0", None)
        )
        self.groupBox_5.setTitle(
            QCoreApplication.translate("MainWindow", "Buffalo High Fat", None)
        )
        self.lblBuffaloFatHigh.setText(
            QCoreApplication.translate("MainWindow", "Fat", None)
        )
        self.lblBuffaloSNFHigh.setText(
            QCoreApplication.translate("MainWindow", " SNF", None)
        )
        self.leBuffaloFatHigh.setText(
            QCoreApplication.translate("MainWindow", "0.0", None)
        )
        self.leBuffaloSNFHigh.setText(
            QCoreApplication.translate("MainWindow", "0.0", None)
        )
        self.groupBox_3.setTitle(
            QCoreApplication.translate("MainWindow", "Machine Data", None)
        )
        self.rbWaterChannel.setText(
            QCoreApplication.translate("MainWindow", "Water", None)
        )
        self.rbCowLowChannel.setText(
            QCoreApplication.translate("MainWindow", "Cow Low", None)
        )
        self.rbBuffaloLowChannel.setText(
            QCoreApplication.translate("MainWindow", "Buffalo Low", None)
        )
        self.rbCowHighChannel.setText(
            QCoreApplication.translate("MainWindow", "Cow High", None)
        )
        self.rbBuffaloHighChannel.setText(
            QCoreApplication.translate("MainWindow", "Buffalo High", None)
        )
        self.groupBox_6.setTitle(
            QCoreApplication.translate("MainWindow", "Reading 1", None)
        )
        self.leWaterReading1.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.leCowLowReading1.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.leCowHighReading1.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.leBuffaloLowReading1.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.leBuffaloHighReading1.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.groupBox_7.setTitle(
            QCoreApplication.translate("MainWindow", "Reading 2", None)
        )
        self.leWaterReading2.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.leCowLowReading2.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.leBuffaloLowReading2.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.leCowHighReading2.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.leBuffaloHighReading2.setText(
            QCoreApplication.translate("MainWindow", "0", None)
        )
        self.cbEnThreeSamples.setText(
            QCoreApplication.translate("MainWindow", "Three Sample", None)
        )
        self.groupBox_4.setTitle(
            QCoreApplication.translate("MainWindow", "Com Port", None)
        )
        self.pbConnect.setText(
            QCoreApplication.translate("MainWindow", "Connect", None)
        )
        self.pbCalcCalibConsts.setText(
            QCoreApplication.translate("MainWindow", "Calculate", None)
        )
        self.pbWriteCalibConsts.setText(
            QCoreApplication.translate("MainWindow", "Write", None)
        )
        self.pbReadMachineOutput.setText(
            QCoreApplication.translate("MainWindow", "Read", None)
        )
        self.label.setText(
            QCoreApplication.translate("MainWindow", "Available Writes:", None)
        )
        self.lblLicType.setText(
            QCoreApplication.translate("MainWindow", " Limited", None)
        )
        self.label_3.setText(
            QCoreApplication.translate("MainWindow", "License Type:", None)
        )
        self.lblAvailWrites.setText(
            QCoreApplication.translate("MainWindow", " 00", None)
        )
        self.lblCompId.setText(
            QCoreApplication.translate("MainWindow", "0000000000", None)
        )
        self.label_4.setText(
            QCoreApplication.translate("MainWindow", "Computer Id:", None)
        )
        self.pbDownloadCalibConsts.setText(
            QCoreApplication.translate("MainWindow", "Download", None)
        )
        self.menuLicense.setTitle(
            QCoreApplication.translate("MainWindow", "License", None)
        )
        self.menuhelp.setTitle(
            QCoreApplication.translate("MainWindow", "help", None)
        )
