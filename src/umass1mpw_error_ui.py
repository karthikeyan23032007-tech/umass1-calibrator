from PySide6.QtWidgets import QDialog
from ui.dlg_error import Ui_dlgError


class UMASS1MPWErrorDlg:
    def __init__(self, parent=None):
        self.dialog = QDialog(parent)
        self.ui = Ui_dlgError()
        self.ui.setupUi(self.dialog)

    def set_text(self, text=''):
        self.ui.lblError.setText(text)

    def set_title(self, text=''):
        self.dialog.setWindowTitle(text)

    def show(self):
        self.dialog.exec()
