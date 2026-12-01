from PySide6.QtWidgets import QDialog
import pyperclip
from ui.dlg_license import Ui_dlgLicenseRegister


class UMASS1MPWLicenseDlg:
    def __init__(self, parent=None, cb_reg_sign=None):
        self.cb_reg_sign = cb_reg_sign
        self.dialog = QDialog(parent)
        self.ui = Ui_dlgLicenseRegister()
        self.ui.setupUi(self.dialog)

        self.ui.pbCopy.clicked.connect(self.copy_id_to_clipboard)
        self.ui.buttonBox.accepted.connect(self.register_signature)

    def get_id(self):
        return self.ui.leIdentifier.text()

    def set_id(self, id_txt=''):
        self.ui.leIdentifier.setText(id_txt)

    def get_key(self):
        return self.ui.leLicenseKey.text()

    def set_key(self, key_txt=''):
        self.ui.leLicenseKey.setText(key_txt)

    def copy_id_to_clipboard(self):
        id_text = self.ui.leIdentifier.text()
        pyperclip.copy(id_text)

    def register_signature(self):
        self.cb_reg_sign()

    def show(self):
        self.dialog.exec()
