from PySide6.QtWidgets import QMainWindow, QWidget
from PySide6.QtCore import QRegularExpression
from PySide6.QtGui import QRegularExpressionValidator, QIntValidator, QDoubleValidator

from ui.ui_calibrator import Ui_MainWindow


class UMASS1MPWUI(QMainWindow):
    def __init__(
        self,
        cb_pass1_updated=None,
        cb_pass2_updated=None,
        cb_pass3_updated=None,
        cb_select_com=None,
        cb_connect=None,
        cb_lock_samples=None,
        cb_enable_three_samples=None,
        cb_select_water_channel=None,
        cb_select_cow_low_channel=None,
        cb_select_cow_high_channel=None,
        cb_select_buf_low_channel=None,
        cb_select_buf_high_channel=None,
        cb_wtr_hw_op1_update=None,
        cb_wtr_hw_op2_update=None,
        cb_cow_fat_low_update=None,
        cb_cow_snf_low_update=None,
        cb_cow_low_hw_op1_update=None,
        cb_cow_low_hw_op2_update=None,
        cb_cow_fat_high_update=None,
        cb_cow_snf_high_update=None,
        cb_cow_high_hw_op1_update=None,
        cb_cow_high_hw_op2_update=None,
        cb_buf_fat_low_update=None,
        cb_buf_snf_low_update=None,
        cb_buf_low_hw_op1_update=None,
        cb_buf_low_hw_op2_update=None,
        cb_buf_fat_high_update=None,
        cb_buf_snf_high_update=None,
        cb_buf_high_hw_op1_update=None,
        cb_buf_high_hw_op2_update=None,
        cb_read_machine_output=None,
        cb_generate_calib_data=None,
        cb_write_calib_data=None,
        cb_download_calib_data=None,
        cb_register_license=None,
        cb_about=None,
    ):
        super().__init__()

        self.cb_pass1_updated = cb_pass1_updated
        self.cb_pass2_updated = cb_pass2_updated
        self.cb_pass3_updated = cb_pass3_updated
        self.cb_select_com = cb_select_com
        self.cb_pb_connect = cb_connect
        self.cb_lock_samples = cb_lock_samples
        self.cb_enable_three_samples = cb_enable_three_samples
        self.cb_read_machine_output = cb_read_machine_output
        self.cb_generate_calib_data = cb_generate_calib_data
        self.cb_write_calib_data = cb_write_calib_data
        self.cb_download_calib_data = cb_download_calib_data
        self.cb_register_license = cb_register_license
        self.cb_select_water_channel = cb_select_water_channel
        self.cb_select_cow_low_channel = cb_select_cow_low_channel
        self.cb_select_cow_high_channel = cb_select_cow_high_channel
        self.cb_select_buf_low_channel = cb_select_buf_low_channel
        self.cb_select_buf_high_channel = cb_select_buf_high_channel
        self.cb_wtr_hw_op1_update = cb_wtr_hw_op1_update
        self.cb_wtr_hw_op2_update = cb_wtr_hw_op2_update
        self.cb_cow_fat_low_update = cb_cow_fat_low_update
        self.cb_cow_snf_low_update = cb_cow_snf_low_update
        self.cb_cow_low_hw_op1_update = cb_cow_low_hw_op1_update
        self.cb_cow_low_hw_op2_update = cb_cow_low_hw_op2_update
        self.cb_cow_fat_high_update = cb_cow_fat_high_update
        self.cb_cow_snf_high_update = cb_cow_snf_high_update
        self.cb_cow_high_hw_op1_update = cb_cow_high_hw_op1_update
        self.cb_cow_high_hw_op2_update = cb_cow_high_hw_op2_update
        self.cb_buf_fat_low_update = cb_buf_fat_low_update
        self.cb_buf_snf_low_update = cb_buf_snf_low_update
        self.cb_buf_low_hw_op1_update = cb_buf_low_hw_op1_update
        self.cb_buf_low_hw_op2_update = cb_buf_low_hw_op2_update
        self.cb_buf_fat_high_update = cb_buf_fat_high_update
        self.cb_buf_snf_high_update = cb_buf_snf_high_update
        self.cb_buf_high_hw_op1_update = cb_buf_high_hw_op1_update
        self.cb_buf_high_hw_op2_update = cb_buf_high_hw_op2_update
        self.cb_about = cb_about

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.set_tab_order()

        cow_low_fat_val = QDoubleValidator()
        cow_low_fat_val.setRange(0.0, 20.0)
        cow_low_fat_val.setDecimals(2)
        cow_low_fat_val.fixup("0.0")
        self.ui.leCowFatLow.setValidator(cow_low_fat_val)

        cow_low_snf_val = QDoubleValidator()
        cow_low_snf_val.setRange(0.0, 20.0)
        cow_low_snf_val.setDecimals(2)
        cow_low_snf_val.fixup("0.0")
        self.ui.leCowSNFLow.setValidator(cow_low_snf_val)

        cow_high_fat_val = QDoubleValidator()
        cow_high_fat_val.setRange(0.0, 20.0)
        cow_high_fat_val.setDecimals(2)
        cow_high_fat_val.fixup("0.0")
        self.ui.leCowFatHigh.setValidator(cow_high_fat_val)

        cow_high_snf_val = QDoubleValidator()
        cow_high_snf_val.setRange(0.0, 20.0)
        cow_high_snf_val.setDecimals(2)
        cow_high_snf_val.fixup("0.0")
        self.ui.leCowSNFHigh.setValidator(cow_high_snf_val)

        baf_low_fat_val = QDoubleValidator()
        baf_low_fat_val.setRange(0.0, 20.0)
        baf_low_fat_val.setDecimals(2)
        baf_low_fat_val.fixup("0.0")
        self.ui.leBuffaloFatLow.setValidator(baf_low_fat_val)

        baf_low_snf_val = QDoubleValidator()
        baf_low_snf_val.setRange(0.0, 20.0)
        baf_low_snf_val.setDecimals(2)
        baf_low_snf_val.fixup("0.0")
        self.ui.leBuffaloSNFLow.setValidator(baf_low_snf_val)

        baf_high_fat_val = QDoubleValidator()
        baf_high_fat_val.setRange(0.0, 20.0)
        baf_high_fat_val.setDecimals(2)
        baf_high_fat_val.fixup("0.0")
        self.ui.leBuffaloFatHigh.setValidator(baf_high_fat_val)

        baf_high_snf_val = QDoubleValidator()
        baf_high_snf_val.setRange(0.0, 20.0)
        baf_high_snf_val.setDecimals(2)
        baf_high_snf_val.fixup("0.0")
        self.ui.leBuffaloSNFHigh.setValidator(baf_high_snf_val)

        wtr_hw_op_val1 = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leWaterReading1.setValidator(wtr_hw_op_val1)

        wtr_hw_op_val2 = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leWaterReading2.setValidator(wtr_hw_op_val2)

        cow_low_hw_op_1_val = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leCowLowReading1.setValidator(cow_low_hw_op_1_val)

        cow_low_hw_op_2_val = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leCowLowReading2.setValidator(cow_low_hw_op_2_val)

        cow_high_hw_op_1_val = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leCowHighReading1.setValidator(cow_high_hw_op_1_val)

        cow_high_hw_op_2_val = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leCowHighReading2.setValidator(cow_high_hw_op_2_val)

        buf_low_hw_op_1_val = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leBuffaloLowReading1.setValidator(buf_low_hw_op_1_val)

        buf_low_hw_op_2_val = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leBuffaloLowReading2.setValidator(buf_low_hw_op_2_val)

        buf_high_hw_op_1_val = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leBuffaloHighReading1.setValidator(buf_high_hw_op_1_val)

        buf_high_hw_op_2_val = QRegularExpressionValidator(QRegularExpression("[0-9A-Fa-f]{1,8}"))
        self.ui.leBuffaloHighReading2.setValidator(buf_high_hw_op_2_val)

        self.ui.spPasswd1.valueChanged.connect(self.pass1_updated)
        self.ui.spPasswd2.valueChanged.connect(self.pass2_updated)
        self.ui.spPasswd3.valueChanged.connect(self.pass3_updated)

        self.ui.cbComSelect1.currentTextChanged.connect(self.select_com)
        self.ui.pbConnect.clicked.connect(self.connect_clicked)

        self.ui.pbReadMachineOutput.clicked.connect(self.read_machine_output_clicked)
        self.ui.pbCalcCalibConsts.clicked.connect(self.generate_calib_data_clicked)
        self.ui.pbWriteCalibConsts.clicked.connect(self.write_calib_data_clicked)
        self.ui.pbDownloadCalibConsts.clicked.connect(self.download_calib_data_clicked)

        self.ui.cbLockSamples.clicked.connect(self.lock_samples_clicked)
        self.ui.cbEnThreeSamples.clicked.connect(self.enable_three_samples_clicked)

        self.ui.rbWaterChannel.clicked.connect(self.select_water_channel)
        self.ui.rbCowLowChannel.clicked.connect(self.select_cow_low_channel)
        self.ui.rbCowHighChannel.clicked.connect(self.select_cow_high_channel)
        self.ui.rbBuffaloLowChannel.clicked.connect(self.select_buffalo_low_channel)
        self.ui.rbBuffaloHighChannel.clicked.connect(self.select_buffalo_high_channel)

        self.ui.leWaterReading1.textChanged.connect(self.wtr_hw_op1_update)
        self.ui.leWaterReading2.textChanged.connect(self.wtr_hw_op2_update)

        self.ui.leCowFatLow.textChanged.connect(self.cow_fat_low_update)
        self.ui.leCowSNFLow.textChanged.connect(self.cow_snf_low_update)
        self.ui.leCowLowReading1.textChanged.connect(self.cow_low_hw_op1_update)
        self.ui.leCowLowReading2.textChanged.connect(self.cow_low_hw_op2_update)

        self.ui.leCowFatHigh.textChanged.connect(self.cow_fat_high_update)
        self.ui.leCowSNFHigh.textChanged.connect(self.cow_snf_high_update)
        self.ui.leCowHighReading1.textChanged.connect(self.cow_high_hw_op1_update)
        self.ui.leCowHighReading2.textChanged.connect(self.cow_high_hw_op2_update)

        self.ui.leBuffaloFatLow.textChanged.connect(self.buf_fat_low_update)
        self.ui.leBuffaloSNFLow.textChanged.connect(self.buf_snf_low_update)
        self.ui.leBuffaloLowReading1.textChanged.connect(self.buf_low_hw_op1_update)
        self.ui.leBuffaloLowReading2.textChanged.connect(self.buf_low_hw_op2_update)

        self.ui.leBuffaloFatHigh.textChanged.connect(self.buf_fat_high_update)
        self.ui.leBuffaloSNFHigh.textChanged.connect(self.buf_snf_high_update)
        self.ui.leBuffaloHighReading1.textChanged.connect(self.buf_high_hw_op1_update)
        self.ui.leBuffaloHighReading2.textChanged.connect(self.buf_high_hw_op2_update)

        self.ui.actionRegister.triggered.connect(self.register_license_clicked)
        self.ui.actionAbout.triggered.connect(self.about_clicked)

    def set_tab_order(self):
        QWidget.setTabOrder(self.ui.spPasswd1, self.ui.spPasswd2)
        QWidget.setTabOrder(self.ui.spPasswd2, self.ui.spPasswd3)
        QWidget.setTabOrder(self.ui.spPasswd3, self.ui.cbLockSamples)
        QWidget.setTabOrder(self.ui.cbLockSamples, self.ui.leCowFatLow)
        QWidget.setTabOrder(self.ui.leCowFatLow, self.ui.leCowSNFLow)
        QWidget.setTabOrder(self.ui.leCowSNFLow, self.ui.leCowFatHigh)
        QWidget.setTabOrder(self.ui.leCowFatHigh, self.ui.leCowSNFHigh)
        QWidget.setTabOrder(self.ui.leCowSNFHigh, self.ui.leBuffaloFatLow)
        QWidget.setTabOrder(self.ui.leBuffaloFatLow, self.ui.leBuffaloSNFLow)
        QWidget.setTabOrder(self.ui.leBuffaloSNFLow, self.ui.leBuffaloFatHigh)
        QWidget.setTabOrder(self.ui.leBuffaloFatHigh, self.ui.leBuffaloSNFHigh)
        QWidget.setTabOrder(self.ui.leBuffaloSNFHigh, self.ui.cbComSelect1)
        QWidget.setTabOrder(self.ui.cbComSelect1, self.ui.cbBaudSelect1)
        QWidget.setTabOrder(self.ui.cbBaudSelect1, self.ui.pbConnect)
        QWidget.setTabOrder(self.ui.pbConnect, self.ui.rbWaterChannel)
        QWidget.setTabOrder(self.ui.rbWaterChannel, self.ui.rbCowLowChannel)
        QWidget.setTabOrder(self.ui.rbCowLowChannel, self.ui.rbCowHighChannel)
        QWidget.setTabOrder(self.ui.rbCowHighChannel, self.ui.rbBuffaloLowChannel)
        QWidget.setTabOrder(self.ui.rbBuffaloLowChannel, self.ui.rbBuffaloHighChannel)
        QWidget.setTabOrder(self.ui.rbBuffaloHighChannel, self.ui.leWaterReading1)
        QWidget.setTabOrder(self.ui.leWaterReading1, self.ui.leWaterReading2)
        QWidget.setTabOrder(self.ui.leWaterReading2, self.ui.leCowLowReading1)
        QWidget.setTabOrder(self.ui.leCowLowReading1, self.ui.leCowLowReading2)
        QWidget.setTabOrder(self.ui.leCowLowReading2, self.ui.leCowHighReading1)
        QWidget.setTabOrder(self.ui.leCowHighReading1, self.ui.leCowHighReading2)
        QWidget.setTabOrder(self.ui.leCowHighReading2, self.ui.leBuffaloLowReading1)
        QWidget.setTabOrder(self.ui.leBuffaloLowReading1, self.ui.leBuffaloLowReading2)
        QWidget.setTabOrder(self.ui.leBuffaloLowReading2, self.ui.leBuffaloHighReading1)
        QWidget.setTabOrder(self.ui.leBuffaloHighReading1, self.ui.leBuffaloHighReading2)
        QWidget.setTabOrder(self.ui.leBuffaloHighReading2, self.ui.pbReadMachineOutput)
        QWidget.setTabOrder(self.ui.pbReadMachineOutput, self.ui.pbCalcCalibConsts)
        QWidget.setTabOrder(self.ui.pbCalcCalibConsts, self.ui.pbWriteCalibConsts)
        QWidget.setTabOrder(self.ui.pbWriteCalibConsts, self.ui.pbDownloadCalibConsts)

    def pass1_updated(self, value):
        if self.cb_pass1_updated is not None:
            self.cb_pass1_updated(value)

    def pass2_updated(self, value):
        if self.cb_pass2_updated is not None:
            self.cb_pass2_updated(value)

    def pass3_updated(self, value):
        if self.cb_pass3_updated is not None:
            self.cb_pass3_updated(value)

    def are_samples_locked(self):
        return self.ui.cbLockSamples.isChecked()

    def disable_sample_edit(self):
        self.ui.leCowFatLow.setEnabled(False)
        self.ui.leCowSNFLow.setEnabled(False)
        self.ui.leCowFatHigh.setEnabled(False)
        self.ui.leCowSNFHigh.setEnabled(False)
        self.ui.leBuffaloFatLow.setEnabled(False)
        self.ui.leBuffaloSNFLow.setEnabled(False)
        self.ui.leBuffaloFatHigh.setEnabled(False)
        self.ui.leBuffaloSNFHigh.setEnabled(False)

    def enable_sample_edit(self):
        self.ui.leCowFatLow.setEnabled(True)
        self.ui.leCowSNFLow.setEnabled(True)
        self.ui.leCowFatHigh.setEnabled(True)
        self.ui.leCowSNFHigh.setEnabled(True)
        self.ui.leBuffaloFatLow.setEnabled(True)
        self.ui.leBuffaloSNFLow.setEnabled(True)
        self.ui.leBuffaloFatHigh.setEnabled(True)
        self.ui.leBuffaloSNFHigh.setEnabled(True)

    def are_three_samples_enabled(self):
        return self.ui.cbEnThreeSamples.isChecked()

    def disable_rest_two_samples(self):
        self.ui.rbBuffaloLowChannel.setEnabled(False)
        self.ui.rbBuffaloHighChannel.setEnabled(False)
        self.ui.leBuffaloFatLow.setEnabled(False)
        self.ui.leBuffaloSNFLow.setEnabled(False)
        self.ui.leBuffaloFatHigh.setEnabled(False)
        self.ui.leBuffaloSNFHigh.setEnabled(False)
        self.ui.leBuffaloLowReading1.setEnabled(False)
        self.ui.leBuffaloLowReading2.setEnabled(False)
        self.ui.leBuffaloHighReading1.setEnabled(False)
        self.ui.leBuffaloHighReading2.setEnabled(False)

    def enable_rest_two_samples(self):
        self.ui.rbBuffaloLowChannel.setEnabled(True)
        self.ui.rbBuffaloHighChannel.setEnabled(True)
        if not self.are_samples_locked():
            self.ui.leBuffaloFatLow.setEnabled(True)
            self.ui.leBuffaloSNFLow.setEnabled(True)
            self.ui.leBuffaloFatHigh.setEnabled(True)
            self.ui.leBuffaloSNFHigh.setEnabled(True)
        self.ui.leBuffaloLowReading1.setEnabled(True)
        self.ui.leBuffaloLowReading2.setEnabled(True)
        self.ui.leBuffaloHighReading1.setEnabled(True)
        self.ui.leBuffaloHighReading2.setEnabled(True)

    def populate_avail_com_ports(self, com_ports):
        self.ui.cbComSelect1.clear()
        self.ui.cbComSelect1.addItems(com_ports)

    def populate_baud_rates(self, baud_rates):
        self.ui.cbBaudSelect1.clear()
        self.ui.cbBaudSelect1.addItems(baud_rates)

    def select_com(self, com_port):
        if self.cb_select_com is not None:
            self.cb_select_com(com_port)

    def get_selected_com(self):
        return self.ui.cbComSelect1.currentText()

    def connect_clicked(self):
        if self.cb_pb_connect is not None:
            self.cb_pb_connect()

    def lock_samples_clicked(self):
        if self.cb_lock_samples is not None:
            self.cb_lock_samples()

    def enable_three_samples_clicked(self):
        if self.cb_enable_three_samples is not None:
            self.cb_enable_three_samples()

    def is_water_channel_selected(self):
        return self.ui.rbWaterChannel.isChecked()

    def is_cow_low_channel_selected(self):
        return self.ui.rbCowLowChannel.isChecked()

    def is_cow_high_channel_selected(self):
        return self.ui.rbCowHighChannel.isChecked()

    def is_buf_low_channel_selected(self):
        return self.ui.rbBuffaloLowChannel.isChecked()

    def is_buf_high_channel_selected(self):
        return self.ui.rbBuffaloHighChannel.isChecked()

    def select_water_channel(self):
        if self.cb_select_water_channel is not None:
            self.cb_select_water_channel()

    def select_cow_low_channel(self):
        if self.cb_select_cow_low_channel is not None:
            self.cb_select_cow_low_channel()

    def select_cow_high_channel(self):
        if self.cb_select_cow_high_channel is not None:
            self.cb_select_cow_high_channel()

    def select_buffalo_low_channel(self):
        if self.cb_select_buf_low_channel is not None:
            self.cb_select_buf_low_channel()

    def select_buffalo_high_channel(self):
        if self.cb_select_buf_high_channel is not None:
            self.cb_select_buf_high_channel()

    def read_machine_output_clicked(self):
        if self.cb_read_machine_output is not None:
            self.cb_read_machine_output()

    def generate_calib_data_clicked(self):
        if self.cb_generate_calib_data is not None:
            self.cb_generate_calib_data()

    def write_calib_data_clicked(self):
        if self.cb_write_calib_data is not None:
            self.cb_write_calib_data()

    def download_calib_data_clicked(self):
        if self.cb_download_calib_data is not None:
            self.cb_download_calib_data()

    def register_license_clicked(self):
        if self.cb_register_license is not None:
            self.cb_register_license()

    def wtr_hw_op1_update(self):
        if self.cb_wtr_hw_op1_update is not None:
            self.cb_wtr_hw_op1_update()

    def wtr_hw_op2_update(self):
        if self.cb_wtr_hw_op2_update is not None:
            self.cb_wtr_hw_op2_update()

    def cow_fat_low_update(self):
        if self.cb_cow_fat_low_update is not None:
            self.cb_cow_fat_low_update()

    def cow_snf_low_update(self):
        if self.cb_cow_snf_low_update is not None:
            self.cb_cow_snf_low_update()

    def cow_low_hw_op1_update(self):
        if self.cb_cow_low_hw_op1_update is not None:
            self.cb_cow_low_hw_op1_update()

    def cow_low_hw_op2_update(self):
        if self.cb_cow_low_hw_op2_update is not None:
            self.cb_cow_low_hw_op2_update()

    def cow_fat_high_update(self):
        if self.cb_cow_fat_high_update is not None:
            self.cb_cow_fat_high_update()

    def cow_snf_high_update(self):
        if self.cb_cow_snf_high_update is not None:
            self.cb_cow_snf_high_update()

    def cow_high_hw_op1_update(self):
        if self.cb_cow_high_hw_op1_update is not None:
            self.cb_cow_high_hw_op1_update()

    def cow_high_hw_op2_update(self):
        if self.cb_cow_high_hw_op2_update is not None:
            self.cb_cow_high_hw_op2_update()

    def buf_fat_low_update(self):
        if self.cb_buf_fat_low_update is not None:
            self.cb_buf_fat_low_update()

    def buf_snf_low_update(self):
        if self.cb_buf_snf_low_update is not None:
            self.cb_buf_snf_low_update()

    def buf_low_hw_op1_update(self):
        if self.cb_buf_low_hw_op1_update is not None:
            self.cb_buf_low_hw_op1_update()

    def buf_low_hw_op2_update(self):
        if self.cb_buf_low_hw_op2_update is not None:
            self.cb_buf_low_hw_op2_update()

    def buf_fat_high_update(self):
        if self.cb_buf_fat_high_update is not None:
            self.cb_buf_fat_high_update()

    def buf_snf_high_update(self):
        if self.cb_buf_snf_high_update is not None:
            self.cb_buf_snf_high_update()

    def buf_high_hw_op1_update(self):
        if self.cb_buf_high_hw_op1_update is not None:
            self.cb_buf_high_hw_op1_update()

    def buf_high_hw_op2_update(self):
        if self.cb_buf_high_hw_op2_update is not None:
            self.cb_buf_high_hw_op2_update()

    def get_password1(self):
        return self.ui.spPasswd1.value()

    def get_password2(self):
        return self.ui.spPasswd2.value()

    def get_password3(self):
        return self.ui.spPasswd3.value()

    def disable_com_settings(self):
        self.ui.cbComSelect1.setEnabled(False)
        self.ui.cbBaudSelect1.setEnabled(False)

    def enable_com_settings(self):
        self.ui.cbComSelect1.setEnabled(True)
        self.ui.cbBaudSelect1.setEnabled(True)

    def disable_lock_samples(self):
        self.ui.cbLockSamples.setEnabled(False)

    def enable_lock_samples(self):
        self.ui.cbLockSamples.setEnabled(True)

    def disable_passwords(self):
        self.ui.spPasswd1.setEnabled(False)
        self.ui.spPasswd2.setEnabled(False)
        self.ui.spPasswd3.setEnabled(False)

    def enable_passwords(self):
        self.ui.spPasswd1.setEnabled(True)
        self.ui.spPasswd2.setEnabled(True)
        self.ui.spPasswd3.setEnabled(True)

    def disable_samples(self):
        self.ui.leCowFatLow.setEnabled(False)
        self.ui.leCowSNFLow.setEnabled(False)
        self.ui.leCowFatHigh.setEnabled(False)
        self.ui.leCowSNFHigh.setEnabled(False)
        self.ui.leBuffaloFatLow.setEnabled(False)
        self.ui.leBuffaloSNFLow.setEnabled(False)
        self.ui.leBuffaloFatHigh.setEnabled(False)
        self.ui.leBuffaloSNFHigh.setEnabled(False)

    def enable_samples(self):
        self.ui.leCowFatLow.setEnabled(True)
        self.ui.leCowSNFLow.setEnabled(True)
        self.ui.leCowFatHigh.setEnabled(True)
        self.ui.leCowSNFHigh.setEnabled(True)
        if not self.are_three_samples_enabled():
            self.ui.leBuffaloFatLow.setEnabled(True)
            self.ui.leBuffaloSNFLow.setEnabled(True)
            self.ui.leBuffaloFatHigh.setEnabled(True)
            self.ui.leBuffaloSNFHigh.setEnabled(True)

    def disable_hw_ops(self):
        self.ui.leWaterReading1.setEnabled(False)
        self.ui.leWaterReading2.setEnabled(False)
        self.ui.leCowLowReading1.setEnabled(False)
        self.ui.leCowLowReading2.setEnabled(False)
        self.ui.leCowHighReading1.setEnabled(False)
        self.ui.leCowHighReading2.setEnabled(False)
        self.ui.leBuffaloLowReading1.setEnabled(False)
        self.ui.leBuffaloLowReading2.setEnabled(False)
        self.ui.leBuffaloHighReading1.setEnabled(False)
        self.ui.leBuffaloHighReading2.setEnabled(False)

    def enable_hw_ops(self):
        self.ui.leWaterReading1.setEnabled(True)
        self.ui.leWaterReading2.setEnabled(True)
        self.ui.leCowLowReading1.setEnabled(True)
        self.ui.leCowLowReading2.setEnabled(True)
        self.ui.leCowHighReading1.setEnabled(True)
        self.ui.leCowHighReading2.setEnabled(True)
        if not self.are_three_samples_enabled():
            self.ui.leBuffaloLowReading1.setEnabled(True)
            self.ui.leBuffaloLowReading2.setEnabled(True)
            self.ui.leBuffaloHighReading1.setEnabled(True)
            self.ui.leBuffaloHighReading2.setEnabled(True)

    def disable_connect_button(self):
        self.ui.pbConnect.setEnabled(False)

    def disable_read_button(self):
        self.ui.pbReadMachineOutput.setEnabled(False)

    def enable_connect_button(self):
        self.ui.pbConnect.setEnabled(True)

    def enable_read_button(self):
        self.ui.pbReadMachineOutput.setEnabled(True)

    def disable_calculate_button(self):
        self.ui.pbCalcCalibConsts.setEnabled(False)

    def enable_calculate_button(self):
        self.ui.pbCalcCalibConsts.setEnabled(True)

    def disable_write_button(self):
        self.ui.pbWriteCalibConsts.setEnabled(False)

    def enable_write_button(self):
        self.ui.pbWriteCalibConsts.setEnabled(True)

    def disable_download_button(self):
        self.ui.pbDownloadCalibConsts.setEnabled(False)

    def enable_download_button(self):
        self.ui.pbDownloadCalibConsts.setEnabled(True)

    def set_water_reading(self, reading1, reading2):
        try:
            reading1 = str(hex(reading1))[2:]
            reading2 = str(hex(reading2))[2:]
        except Exception:
            reading1 = reading2 = "0"
        self.ui.leWaterReading1.setText(reading1)
        self.ui.leWaterReading2.setText(reading2)

    def get_water_reading1(self):
        reading = self.ui.leWaterReading1.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def get_water_reading2(self):
        reading = self.ui.leWaterReading2.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def _parse_float_field(self, line_edit, backspace_widget=None):
        val = 0.0
        text = line_edit.text()
        if len(text) == 0:
            return val
        if text[-1] == ".":
            text = text.replace(".", "")
        if len(text) == 0:
            return val
        if text[-1] in (",", "E", "e"):
            text = text[:-1]
            (backspace_widget or line_edit).backspace()
        if len(text) == 0:
            return val
        try:
            val = float(text)
        except Exception:
            val = 0.0
        return val

    def get_cow_fat_low(self):
        return self._parse_float_field(self.ui.leCowFatLow)

    def get_cow_snf_low(self):
        return self._parse_float_field(self.ui.leCowSNFLow)

    def set_cow_low_reading(self, reading1, reading2):
        try:
            reading1 = str(hex(reading1))[2:]
            reading2 = str(hex(reading2))[2:]
        except Exception:
            reading1 = reading2 = "0"
        self.ui.leCowLowReading1.setText(reading1)
        self.ui.leCowLowReading2.setText(reading2)

    def get_cow_low_reading1(self):
        reading = self.ui.leCowLowReading1.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def get_cow_low_reading2(self):
        reading = self.ui.leCowLowReading2.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def get_cow_fat_high(self):
        return self._parse_float_field(self.ui.leCowFatHigh)

    def get_cow_snf_high(self):
        return self._parse_float_field(self.ui.leCowSNFHigh)

    def set_cow_high_reading(self, reading1, reading2):
        try:
            reading1 = str(hex(reading1))[2:]
            reading2 = str(hex(reading2))[2:]
        except Exception:
            reading1 = reading2 = "0"
        self.ui.leCowHighReading1.setText(reading1)
        self.ui.leCowHighReading2.setText(reading2)

    def get_cow_high_reading1(self):
        reading = self.ui.leCowHighReading1.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def get_cow_high_reading2(self):
        reading = self.ui.leCowHighReading2.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def set_buf_low_reading(self, reading1, reading2):
        try:
            reading1 = str(hex(reading1))[2:]
            reading2 = str(hex(reading2))[2:]
        except Exception:
            reading1 = reading2 = "0"
        self.ui.leBuffaloLowReading1.setText(reading1)
        self.ui.leBuffaloLowReading2.setText(reading2)

    def get_buf_fat_low(self):
        return self._parse_float_field(self.ui.leBuffaloFatLow)

    def get_buf_snf_low(self):
        return self._parse_float_field(self.ui.leBuffaloSNFLow)

    def get_buf_low_reading1(self):
        reading = self.ui.leBuffaloLowReading1.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def get_buf_low_reading2(self):
        reading = self.ui.leBuffaloLowReading2.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def set_buf_high_reading(self, reading1, reading2):
        try:
            reading1 = str(hex(reading1))[2:]
            reading2 = str(hex(reading2))[2:]
        except Exception:
            reading1 = reading2 = "0"
        self.ui.leBuffaloHighReading1.setText(reading1)
        self.ui.leBuffaloHighReading2.setText(reading2)

    def get_buf_fat_high(self):
        return self._parse_float_field(
            self.ui.leBuffaloFatHigh, backspace_widget=self.ui.leCowFatLow
        )

    def get_buf_snf_high(self):
        return self._parse_float_field(self.ui.leBuffaloSNFHigh)

    def get_buf_high_reading1(self):
        reading = self.ui.leBuffaloHighReading1.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def get_buf_high_reading2(self):
        reading = self.ui.leBuffaloHighReading2.text()
        try:
            reading = int(reading, 16)
        except Exception:
            reading = 0
        return reading

    def set_progress(self, value):
        if value < 0:
            value = 0
        if value > 100:
            value = 100
        self.ui.pbProg1.setValue(value)

    def disable_water_op(self):
        self.ui.leWaterReading1.setEnabled(False)
        self.ui.leWaterReading2.setEnabled(False)

    def enable_water_op(self):
        self.ui.leWaterReading1.setEnabled(True)
        self.ui.leWaterReading2.setEnabled(True)

    def disable_cow_low_op(self):
        self.ui.leCowLowReading1.setEnabled(False)
        self.ui.leCowLowReading2.setEnabled(False)

    def enable_cow_low_op(self):
        self.ui.leCowLowReading1.setEnabled(True)
        self.ui.leCowLowReading2.setEnabled(True)

    def disable_cow_high_op(self):
        self.ui.leCowHighReading1.setEnabled(False)
        self.ui.leCowHighReading2.setEnabled(False)

    def enable_cow_high_op(self):
        self.ui.leCowHighReading1.setEnabled(True)
        self.ui.leCowHighReading2.setEnabled(True)

    def disable_buf_low_op(self):
        self.ui.leBuffaloLowReading1.setEnabled(False)
        self.ui.leBuffaloLowReading2.setEnabled(False)

    def enable_buf_low_op(self):
        self.ui.leBuffaloLowReading1.setEnabled(True)
        self.ui.leBuffaloLowReading2.setEnabled(True)

    def disable_buf_high_op(self):
        self.ui.leBuffaloHighReading1.setEnabled(False)
        self.ui.leBuffaloHighReading2.setEnabled(False)

    def enable_buf_high_op(self):
        self.ui.leBuffaloHighReading1.setEnabled(True)
        self.ui.leBuffaloHighReading2.setEnabled(True)

    def enable_btns(self):
        self.ui.pbConnect.setEnabled(True)
        self.ui.pbReadMachineOutput.setEnabled(True)
        self.ui.pbCalcCalibConsts.setEnabled(True)
        self.ui.pbWriteCalibConsts.setEnabled(True)
        self.ui.pbDownloadCalibConsts.setEnabled(True)

    def disable_btns(self):
        self.ui.pbConnect.setEnabled(False)
        self.ui.pbReadMachineOutput.setEnabled(False)
        self.ui.pbCalcCalibConsts.setEnabled(False)
        self.ui.pbWriteCalibConsts.setEnabled(False)
        self.ui.pbDownloadCalibConsts.setEnabled(False)

    def update_license(self, type_txt="Limited", avl_writes_txt="00"):
        if isinstance(type_txt, str) is True:
            self.ui.lblLicType.setText(type_txt)
        else:
            self.ui.lblLicType.setText("")

        if isinstance(avl_writes_txt, str) is True:
            self.ui.lblAvailWrites.setText(avl_writes_txt)
        else:
            self.ui.lblAvailWrites.setText("")

    def about_clicked(self):
        if self.cb_about is not None:
            self.cb_about()

    def set_lic_type_and_num_writes(self, lic_type="", num_writes=""):
        self.ui.lblLicType.setText(lic_type)
        self.ui.lblAvailWrites.setText(num_writes)

    def set_computer_id(self, computer_id):
        self.ui.lblCompId.setText(computer_id)
