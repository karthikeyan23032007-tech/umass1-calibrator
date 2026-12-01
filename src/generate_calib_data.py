from PySide6.QtCore import QThread, Signal
from calibration_data import (
    CalibrationData,
    CALIB_SUCCESS,
    CALIB_INVALID_DATA,
    CALIB_INVALID_SAMPLE_DATA,
    CALIB_INVALID_HW_OP,
)


class GenerateCalibDataWorker(QThread):
    update_progress = Signal(int)

    def __init__(self, data):
        QThread.__init__(self)
        self.machine_data = data
        self.en_three_sample = False
        self.calib_data = None

    def set_en_three_sample(self, enable=False):
        self.en_three_sample = enable

    def run(self):
        self.update_progress.emit(0)

        self.calib_data = CalibrationData(
            water_op1=self.machine_data.get_water_reading1(),
            water_op2=self.machine_data.get_water_reading2(),
            cow_fat_low=self.machine_data.get_cow_fat_low(),
            cow_snf_low=self.machine_data.get_cow_snf_low(),
            cow_low_op1=self.machine_data.get_cow_low_reading1(),
            cow_low_op2=self.machine_data.get_cow_low_reading2(),
            cow_fat_high=self.machine_data.get_cow_fat_high(),
            cow_snf_high=self.machine_data.get_cow_snf_high(),
            cow_high_op1=self.machine_data.get_cow_high_reading1(),
            cow_high_op2=self.machine_data.get_cow_high_reading2(),
            buf_fat_low=self.machine_data.get_buf_fat_low(),
            buf_snf_low=self.machine_data.get_buf_snf_low(),
            buf_low_op1=self.machine_data.get_buf_low_reading1(),
            buf_low_op2=self.machine_data.get_buf_low_reading2(),
            buf_fat_high=self.machine_data.get_buf_fat_high(),
            buf_snf_high=self.machine_data.get_buf_snf_high(),
            buf_high_op1=self.machine_data.get_buf_high_reading1(),
            buf_high_op2=self.machine_data.get_buf_high_reading2(),
            three_sample=self.en_three_sample,
            cb_update_progress=self.update_progress.emit,
        )

        error = self.calib_data.calculate_data()
        self.machine_data.set_error(error=error)
        c_const1 = c_const2 = c_const3 = c_const4 = c_const5 = c_const6 = 0
        m_const1 = m_const2 = m_const3 = m_const4 = m_const5 = m_const6 = 0
        b_const1 = b_const2 = b_const3 = b_const4 = b_const5 = b_const6 = 0
        if error == CALIB_SUCCESS:
            c_const1, c_const2, c_const3, c_const4, c_const5, c_const6 = self.calib_data.get_cow_milk_consts()
            m_const1, m_const2, m_const3, m_const4, m_const5, m_const6 = self.calib_data.get_mixed_milk_constants()
            b_const1, b_const2, b_const3, b_const4, b_const5, b_const6 = self.calib_data.get_buffalo_milk_constants()
            self.machine_data.set_status('Successfully Generated Calibration Data')
        elif error == CALIB_INVALID_DATA:
            self.machine_data.set_status('Error!!! Invalid Sample Data or Hardware output')
        elif error == CALIB_INVALID_SAMPLE_DATA:
            self.machine_data.set_status('Error!!! Invalid Sample Data')
        elif error == CALIB_INVALID_HW_OP:
            self.machine_data.set_status('Error!!! Invalid Hardware output')

        self.machine_data.set_cow_milk_consts(c_const1, c_const2, c_const3, c_const4, c_const5, c_const6)
        self.machine_data.set_mixed_milk_consts(m_const1, m_const2, m_const3, m_const4, m_const5, m_const6)
        self.machine_data.set_buffalo_milk_consts(b_const1, b_const2, b_const3, b_const4, b_const5, b_const6)

        self.machine_data.calculate_crc()

        self.calib_data = None

        self.update_progress.emit(100)
