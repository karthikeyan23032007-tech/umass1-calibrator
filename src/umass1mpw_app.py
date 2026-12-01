from PySide6.QtWidgets import QApplication, QFileDialog
from PySide6.QtGui import QIcon

from umass1mpw_ui import UMASS1MPWUI
from umass1mpw_error_ui import UMASS1MPWErrorDlg
from umass1mpw_license_ui import UMASS1MPWLicenseDlg

from license import License
from com import populate_com_ports
from machine_data import MachineData
from connect import ConnectWorker
from read_machine_output import (
    ReadMachineOutputWorker,
    READING_CHANNEL_WTR,
    READING_CHANNEL_COW_LOW,
    READING_CHANNEL_COW_HIGH,
    READING_CHANNEL_BUF_LOW,
    READING_CHANNEL_BUF_HIGH,
)
from generate_calib_data import GenerateCalibDataWorker, CALIB_SUCCESS
from write_calib_data import WriteCalibDataWorker
from download_calib_data import DownloadCalibDataWorker


class UMASS1MPWApp:
    def __init__(
        self,
        args=None,
        type=type,
        version='v0.0',
        hive=None,
        key_path=None,
        icon=None,
        enc_key1=None,
        enc_key2=None,
    ):
        self.app_type = type
        self.app_version = version
        self.app_args = args
        self.reg_hive = hive
        self.reg_key_path = key_path
        self.enc_key1 = enc_key1
        self.enc_key2 = enc_key2
        self.reading_channel = READING_CHANNEL_WTR
        self.en_three_sample = False

        self.app = QApplication(self.app_args)

        self.ui = UMASS1MPWUI(
            cb_pass1_updated=self.pass1_updated,
            cb_pass2_updated=self.pass2_updated,
            cb_pass3_updated=self.pass3_updated,
            cb_select_com=self.select_com,
            cb_connect=self.connect_machine,
            cb_lock_samples=self.lock_samples,
            cb_enable_three_samples=self.enable_three_samples,
            cb_select_water_channel=self.select_water_channel,
            cb_select_cow_low_channel=self.select_cow_low_channel,
            cb_select_cow_high_channel=self.select_cow_high_channel,
            cb_select_buf_low_channel=self.select_buf_low_channel,
            cb_select_buf_high_channel=self.select_buf_high_channel,
            cb_wtr_hw_op1_update=self.wtr_hw_op1_update,
            cb_wtr_hw_op2_update=self.wtr_hw_op2_update,
            cb_cow_fat_low_update=self.cow_fat_low_update,
            cb_cow_snf_low_update=self.cow_snf_low_update,
            cb_cow_low_hw_op1_update=self.cow_low_hw_op1_update,
            cb_cow_low_hw_op2_update=self.cow_low_hw_op2_update,
            cb_cow_fat_high_update=self.cow_fat_high_update,
            cb_cow_snf_high_update=self.cow_snf_high_update,
            cb_cow_high_hw_op1_update=self.cow_high_hw_op1_update,
            cb_cow_high_hw_op2_update=self.cow_high_hw_op2_update,
            cb_buf_fat_low_update=self.buf_fat_low_update,
            cb_buf_snf_low_update=self.buf_snf_low_update,
            cb_buf_low_hw_op1_update=self.buf_low_hw_op1_update,
            cb_buf_low_hw_op2_update=self.buf_low_hw_op2_update,
            cb_buf_fat_high_update=self.buf_fat_high_update,
            cb_buf_snf_high_update=self.buf_snf_high_update,
            cb_buf_high_hw_op1_update=self.buf_high_hw_op1_update,
            cb_buf_high_hw_op2_update=self.buf_high_hw_op2_update,
            cb_read_machine_output=self.read_machine_output,
            cb_generate_calib_data=self.generate_calib_data,
            cb_write_calib_data=self.write_calib_data,
            cb_download_calib_data=self.download_calib_data,
            cb_register_license=self.launch_register_lic_dlg,
            cb_about=self.about_dlg,
        )

        self.ui.disable_water_op()
        self.ui.setWindowIcon(QIcon(icon))
        self.dlg_error = UMASS1MPWErrorDlg(self.ui)

        self.license = License(
            hive=self.reg_hive,
            key_path=self.reg_key_path,
            key_1=self.enc_key1,
            key_2=self.enc_key2,
            cb_error=self.license_error,
            cb_success=self.license_update,
        )

        computer_id = self.license.get_computer_id()
        self.ui.set_computer_id(computer_id)

        type, num_writes = self.license.get_type_and_num_writes()
        self.ui.set_lic_type_and_num_writes(type, num_writes)

        self.dlg_license = UMASS1MPWLicenseDlg(self.ui, self.register_license)

        self.machine_data = MachineData()

        available_ports = ['Select Port']
        lst_ports = populate_com_ports()
        if len(lst_ports) > 0:
            available_ports = available_ports + lst_ports

        self.ui.populate_avail_com_ports(available_ports=available_ports)

        available_bauds = ['Baud: 1200']
        self.ui.populate_baud_rates(available_bauds=available_bauds)

        self.connect_worker = ConnectWorker(self.machine_data)
        self.connect_worker.update_progress.connect(self.connect_worker_progress)

        self.read_machine_output_worker = ReadMachineOutputWorker(self.machine_data)
        self.read_machine_output_worker.update_progress.connect(self.read_machine_output_worker_progress)

        self.gen_calib_data_worker = GenerateCalibDataWorker(self.machine_data)
        self.gen_calib_data_worker.update_progress.connect(self.gen_calib_data_progress)

        self.write_calib_data_worker = WriteCalibDataWorker(self.machine_data)
        self.write_calib_data_worker.update_progress.connect(self.write_calib_data_progress)

        self.download_calib_data_worker = DownloadCalibDataWorker(self.machine_data)
        self.download_calib_data_worker.update_progress.connect(self.download_calib_data_progress)

        self.ui.disable_write_button()
        self.ui.disable_download_button()

    def license_error(self, title, text):
        self.dlg_error.set_title(text=title)
        self.dlg_error.set_text(text=text)
        self.dlg_error.show()

    def license_update(self, type_txt='Limited', balance_txt='00'):
        self.ui.update_license(type_txt=type_txt, avl_writes_txt=balance_txt)

    def pass1_updated(self):
        password = self.ui.get_password1()
        self.machine_data.set_password1(password=password)

    def pass2_updated(self):
        password = self.ui.get_password2()
        self.machine_data.set_password2(password=password)

    def pass3_updated(self):
        password = self.ui.get_password3()
        self.machine_data.set_password3(password=password)

    def disable_items_on_connect(self):
        self.ui.disable_com_settings()
        self.ui.disable_connect_button()
        self.ui.disable_read_button()
        self.ui.disable_calculate_button()
        self.ui.disable_write_button()
        self.ui.disable_download_button()

    def enable_items_on_connect(self):
        self.ui.enable_com_settings()
        self.ui.enable_connect_button()
        self.ui.enable_read_button()
        self.ui.enable_calculate_button()
        self.ui.enable_write_button()
        self.ui.enable_download_button()

    def select_com(self):
        com = self.ui.get_selected_com()
        self.machine_data.set_com_port(com)

    def connect_machine(self):
        if self.license.is_license_valid(dec_cnt=False) is False:
            self.license_error('Error!!!', 'Invalid or Expired License')
            return

        self.disable_items_on_connect()
        self.connect_worker.start()

    def connect_worker_progress(self, progress):
        self.ui.set_progress(progress)
        if progress == 100:
            self.license_error('Info', self.machine_data.get_status())
            self.enable_items_on_connect()
            self.ui.set_progress(0)

    def lock_samples(self):
        if self.ui.are_samples_locked() is True:
            self.ui.disable_sample_edit()
            return
        self.ui.enable_sample_edit()

    def enable_three_samples(self):
        if self.ui.are_three_samples_enabled() is True:
            self.ui.disable_rest_two_samples()
            self.en_three_sample = True
            return
        self.ui.enable_rest_two_samples()
        self.en_three_sample = False

    def select_water_channel(self):
        if self.ui.is_water_channel_selected() is True:
            self.ui.disable_water_op()
            self.ui.enable_cow_low_op()
            if self.en_three_sample is False:
                self.ui.enable_cow_high_op()
                self.ui.enable_buf_low_op()
            self.ui.enable_buf_high_op()
            self.reading_channel = READING_CHANNEL_WTR

    def select_cow_low_channel(self):
        if self.ui.is_cow_low_channel_selected() is True:
            self.ui.enable_water_op()
            self.ui.disable_cow_low_op()
            if self.en_three_sample is False:
                self.ui.enable_cow_high_op()
                self.ui.enable_buf_low_op()
            self.ui.enable_buf_high_op()
            self.reading_channel = READING_CHANNEL_COW_LOW

    def select_cow_high_channel(self):
        if self.ui.is_cow_high_channel_selected() is True:
            self.ui.enable_water_op()
            self.ui.enable_cow_low_op()
            self.ui.disable_cow_high_op()
            if self.en_three_sample is False:
                self.ui.enable_buf_low_op()
            self.ui.enable_buf_high_op()
            self.reading_channel = READING_CHANNEL_COW_HIGH

    def select_buf_low_channel(self):
        if self.ui.is_buf_low_channel_selected() is True:
            self.ui.enable_water_op()
            self.ui.enable_cow_low_op()
            if self.en_three_sample is False:
                self.ui.enable_cow_high_op()
            self.ui.disable_buf_low_op()
            self.ui.enable_buf_high_op()
            self.reading_channel = READING_CHANNEL_BUF_LOW

    def select_buf_high_channel(self):
        if self.ui.is_buf_high_channel_selected() is True:
            self.ui.enable_water_op()
            self.ui.enable_cow_low_op()
            if self.en_three_sample is False:
                self.ui.enable_cow_high_op()
                self.ui.enable_buf_low_op()
            self.ui.disable_buf_high_op()
            self.reading_channel = READING_CHANNEL_BUF_HIGH

    def wtr_hw_op1_update(self):
        reading = self.ui.get_water_reading1()
        self.machine_data.set_water_reading1(reading)

    def wtr_hw_op2_update(self):
        reading = self.ui.get_water_reading2()
        self.machine_data.set_water_reading2(reading)

    def cow_fat_low_update(self):
        fat = self.ui.get_cow_fat_low()
        self.machine_data.set_cow_fat_low(fat)

    def cow_snf_low_update(self):
        snf = self.ui.get_cow_snf_low()
        self.machine_data.set_cow_snf_low(snf)

    def cow_low_hw_op1_update(self):
        reading = self.ui.get_cow_low_reading1()
        self.machine_data.set_cow_low_reading1(reading)

    def cow_low_hw_op2_update(self):
        reading = self.ui.get_cow_low_reading2()
        self.machine_data.set_cow_low_reading2(reading)

    def cow_fat_high_update(self):
        fat = self.ui.get_cow_fat_high()
        self.machine_data.set_cow_fat_high(fat)

    def cow_snf_high_update(self):
        snf = self.ui.get_cow_snf_high()
        self.machine_data.set_cow_snf_high(snf)

    def cow_high_hw_op1_update(self):
        reading = self.ui.get_cow_high_reading1()
        self.machine_data.set_cow_high_reading1(reading)

    def cow_high_hw_op2_update(self):
        reading = self.ui.get_cow_high_reading2()
        self.machine_data.set_cow_high_reading2(reading)

    def buf_fat_low_update(self):
        fat = self.ui.get_buf_fat_low()
        self.machine_data.set_buf_fat_low(fat)

    def buf_snf_low_update(self):
        snf = self.ui.get_buf_snf_low()
        self.machine_data.set_buf_snf_low(snf)

    def buf_low_hw_op1_update(self):
        reading = self.ui.get_buf_low_reading1()
        self.machine_data.set_buf_low_reading1(reading)

    def buf_low_hw_op2_update(self):
        reading = self.ui.get_buf_low_reading2()
        self.machine_data.set_buf_low_reading2(reading)

    def buf_fat_high_update(self):
        fat = self.ui.get_buf_fat_high()
        self.machine_data.set_buf_fat_high(fat)

    def buf_snf_high_update(self):
        snf = self.ui.get_buf_snf_high()
        self.machine_data.set_buf_snf_high(snf)

    def buf_high_hw_op1_update(self):
        reading = self.ui.get_buf_high_reading1()
        self.machine_data.set_buf_high_reading1(reading)

    def buf_high_hw_op2_update(self):
        reading = self.ui.get_buf_high_reading2()
        self.machine_data.set_buf_high_reading2(reading)

    def disable_items_on_read(self):
        self.ui.disable_com_settings()
        self.ui.disable_connect_button()
        self.ui.disable_read_button()
        self.ui.disable_calculate_button()
        self.ui.disable_write_button()
        self.ui.disable_download_button()

    def enable_items_on_read(self):
        self.ui.enable_com_settings()
        self.ui.enable_connect_button()
        self.ui.enable_read_button()
        self.ui.enable_calculate_button()
        self.ui.enable_lock_samples()

    def read_machine_output(self):
        if self.license.is_license_valid(dec_cnt=False) is False:
            self.license_error('Error!!!', 'Invalid or Expired License')
            return

        self.disable_items_on_read()
        self.read_machine_output_worker.set_reading_channel(self.reading_channel)
        self.read_machine_output_worker.start()

    def read_machine_output_worker_progress(self, progress):
        self.ui.set_progress(progress)
        if progress == 100:
            if self.reading_channel == READING_CHANNEL_WTR:
                reading1 = self.machine_data.get_water_reading1()
                reading2 = self.machine_data.get_water_reading2()
                self.ui.set_water_reading(reading1, reading2)
            elif self.reading_channel == READING_CHANNEL_COW_LOW:
                reading1 = self.machine_data.get_cow_low_reading1()
                reading2 = self.machine_data.get_cow_low_reading2()
                self.ui.set_cow_low_reading(reading1, reading2)
            elif self.reading_channel == READING_CHANNEL_COW_HIGH:
                reading1 = self.machine_data.get_cow_high_reading1()
                reading2 = self.machine_data.get_cow_high_reading2()
                self.ui.set_cow_high_reading(reading1, reading2)
            elif self.reading_channel == READING_CHANNEL_BUF_LOW:
                reading1 = self.machine_data.get_buf_low_reading1()
                reading2 = self.machine_data.get_buf_low_reading2()
                self.ui.set_buf_low_reading(reading1, reading2)
            elif self.reading_channel == READING_CHANNEL_BUF_HIGH:
                reading1 = self.machine_data.get_buf_high_reading1()
                reading2 = self.machine_data.get_buf_high_reading2()
                self.ui.set_buf_high_reading(reading1, reading2)

            self.license_error('Info', self.machine_data.get_status())
            self.enable_items_on_read()
            self.ui.set_progress(0)

    def disable_items_on_calculate(self):
        self.ui.disable_read_button()
        self.ui.disable_calculate_button()
        self.ui.disable_write_button()
        self.ui.disable_download_button()
        self.ui.disable_passwords()
        self.ui.disable_lock_samples()
        self.ui.disable_samples()
        self.ui.disable_hw_ops()

    def enable_items_on_calculate(self, error):
        self.ui.enable_read_button()
        self.ui.enable_calculate_button()
        if error == CALIB_SUCCESS:
            self.ui.enable_write_button()
            self.ui.enable_download_button()
        self.ui.enable_passwords()
        self.ui.enable_lock_samples()
        self.ui.enable_samples()
        self.ui.enable_hw_ops()

    def generate_calib_data(self):
        if self.license.is_license_valid(dec_cnt=False) is False:
            self.license_error('Error!!!', 'Invalid or Expired License')
            return

        self.disable_items_on_calculate()
        self.gen_calib_data_worker.set_en_three_sample(self.en_three_sample)
        self.gen_calib_data_worker.start()

    def gen_calib_data_progress(self, progress):
        self.ui.set_progress(progress)
        if progress == 100:
            self.license_error('Info', self.machine_data.get_status())
            self.enable_items_on_calculate(self.machine_data.get_error())
            self.ui.set_progress(0)

    def disable_items_on_write(self):
        self.ui.disable_com_settings()
        self.ui.disable_connect_button()
        self.ui.disable_read_button()
        self.ui.disable_calculate_button()
        self.ui.disable_write_button()
        self.ui.disable_download_button()

    def enable_items_on_write(self):
        self.ui.enable_com_settings()
        self.ui.enable_connect_button()
        self.ui.enable_read_button()
        self.ui.enable_calculate_button()
        self.ui.enable_write_button()
        self.ui.enable_download_button()

    def write_calib_data(self):
        if self.license.is_license_valid(dec_cnt=True) is False:
            self.license_error('Error!!!', 'Invalid or Expired License')
            return

        self.disable_items_on_write()
        self.write_calib_data_worker.start()

    def write_calib_data_progress(self, progress):
        self.ui.set_progress(progress)
        if progress == 100:
            self.license_error('Info', self.machine_data.get_status())
            self.enable_items_on_write()
            self.ui.set_progress(0)

    def download_calib_data(self):
        options = QFileDialog.Options()
        options |= QFileDialog.DontUseNativeDialog
        filename, dirpath = QFileDialog.getSaveFileName(
            self.ui,
            'QFileDialog.getSaveFileName()',
            '',
            'Intel Hex Files (*.hex);;All Files (*)',
            options=options,
        )
        if filename is None or filename == '':
            return

        if self.license.is_license_valid(dec_cnt=True) is False:
            self.license_error('Error!!!', 'Invalid or Expired License')
            return

        self.disable_items_on_write()
        self.download_calib_data_worker.set_file_path(filename)
        self.download_calib_data_worker.start()

    def download_calib_data_progress(self, progress):
        self.ui.set_progress(progress)
        if progress == 100:
            self.license_error('Info', self.machine_data.get_status())
            self.enable_items_on_write()
            self.ui.set_progress(0)

    def launch_register_lic_dlg(self):
        if self.license.open() is False:
            return

        enc_id = self.license.get_encrypted_id()
        if enc_id is None:
            self.license_error('Error!!!', 'Generating Identifier')
            self.license.close()

        self.dlg_license.set_id(enc_id)
        self.dlg_license.show()
        self.license.close()

    def register_license(self):
        enc_id = self.dlg_license.get_id()
        if enc_id is None or enc_id == '':
            self.license_error('Error!!!', 'Invalid Identifier')
            return

        enc_key = self.dlg_license.get_key()
        if enc_key is None or enc_key == '':
            self.license_error('Error!!!', 'Invalid key')
            return

        self.license.register_signature(enc_id, enc_key)

    def about_dlg(self):
        self.license_error('About', 'Single Machine Online Calibrator ' + self.app_version)

    def run(self):
        self.ui.show()
        self.app.exec()
