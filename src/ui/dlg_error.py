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
    QLabel, QSizePolicy, QWidget,
)


class Ui_dlgError(object):
    def setupUi(self, dlgError):
        if not dlgError.objectName():
            dlgError.setObjectName("dlgError")
        dlgError.resize(320, 240)
        self.buttonBox = QDialogButtonBox(dlgError)
        self.buttonBox.setObjectName("buttonBox")
        self.buttonBox.setGeometry(QRect(10, 200, 301, 32))
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(
            QDialogButtonBox.StandardButton.Cancel | QDialogButtonBox.StandardButton.Ok
        )
        self.lblError = QLabel(dlgError)
        self.lblError.setObjectName("lblError")
        self.lblError.setGeometry(QRect(50, 70, 221, 61))
        self.lblError.setAlignment(
            Qt.AlignmentFlag.AlignLeading | Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
        )
        self.lblError.setWordWrap(True)

        self.retranslateUi(dlgError)
        self.buttonBox.accepted.connect(dlgError.accept)
        self.buttonBox.rejected.connect(dlgError.reject)

        QMetaObject.connectSlotsByName(dlgError)

    def retranslateUi(self, dlgError):
        dlgError.setWindowTitle(QCoreApplication.translate("dlgError", "Dialog", None))
        self.lblError.setText(
            QCoreApplication.translate(
                "dlgError", "Error!!! Cannot Register or Validate the License", None
            )
        )
