from PySide6.QtCore import (
    QCoreApplication, QDate, QDateTime, QLocale, QMetaObject,
    QObject, QPoint, QRect, QSize, QTime, QUrl, Qt,
)
from PySide6.QtGui import (
    QBrush, QColor, QConicalGradient, QCursor, QFont, QFontDatabase,
    QGradient, QIcon, QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform,
)
from PySide6.QtWidgets import (
    QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QLabel, QLineEdit, QPushButton, QSizePolicy, QWidget,
)


class Ui_dlgLicenseRegister(object):
    def setupUi(self, dlgLicenseRegister):
        if not dlgLicenseRegister.objectName():
            dlgLicenseRegister.setObjectName("dlgLicenseRegister")
        dlgLicenseRegister.resize(640, 320)
        self.buttonBox = QDialogButtonBox(dlgLicenseRegister)
        self.buttonBox.setObjectName("buttonBox")
        self.buttonBox.setGeometry(QRect(100, 260, 441, 32))
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(
            QDialogButtonBox.StandardButton.Cancel | QDialogButtonBox.StandardButton.Ok
        )
        self.label = QLabel(dlgLicenseRegister)
        self.label.setObjectName("label")
        self.label.setGeometry(QRect(20, 60, 521, 21))
        self.label.setWordWrap(True)
        self.leIdentifier = QLineEdit(dlgLicenseRegister)
        self.leIdentifier.setObjectName("leIdentifier")
        self.leIdentifier.setEnabled(True)
        self.leIdentifier.setGeometry(QRect(20, 90, 521, 22))
        self.leIdentifier.setMaxLength(300)
        self.leIdentifier.setReadOnly(True)
        self.leLicenseKey = QLineEdit(dlgLicenseRegister)
        self.leLicenseKey.setObjectName("leLicenseKey")
        self.leLicenseKey.setGeometry(QRect(20, 170, 521, 22))
        self.leLicenseKey.setMaxLength(300)
        self.label_2 = QLabel(dlgLicenseRegister)
        self.label_2.setObjectName("label_2")
        self.label_2.setGeometry(QRect(20, 140, 221, 21))
        self.label_2.setWordWrap(True)
        self.pbCopy = QPushButton(dlgLicenseRegister)
        self.pbCopy.setObjectName("pbCopy")
        self.pbCopy.setGeometry(QRect(560, 90, 61, 24))

        self.retranslateUi(dlgLicenseRegister)
        self.buttonBox.accepted.connect(dlgLicenseRegister.accept)
        self.buttonBox.rejected.connect(dlgLicenseRegister.reject)

        QMetaObject.connectSlotsByName(dlgLicenseRegister)

    def retranslateUi(self, dlgLicenseRegister):
        dlgLicenseRegister.setWindowTitle(
            QCoreApplication.translate("dlgLicenseRegister", "Register License", None)
        )
        self.label.setText(
            QCoreApplication.translate("dlgLicenseRegister", "Report this Identifier", None)
        )
        self.leIdentifier.setText("")
        self.label_2.setText(
            QCoreApplication.translate("dlgLicenseRegister", "Enter License Key:", None)
        )
        self.pbCopy.setText(QCoreApplication.translate("dlgLicenseRegister", "Copy", None))
