from PySide6.QtCore import QThread, Signal
from com import Com

READING_CHANNEL_WTR = 1
READING_CHANNEL_COW_LOW = 2
READING_CHANNEL_COW_HIGH = 3
READING_CHANNEL_BUF_LOW = 4
READING_CHANNEL_BUF_HIGH = 5


class ReadMachineOutputWorker(QThread):
    update_progress = Signal(int)

    def __init__(self, data):
        QThread.__init__(self)
        self.machine_data = data
        self.reading_channel = READING_CHANNEL_WTR

    def set_reading_channel(self, channel):
        self.reading_channel = channel

    def get_reading_channel(self):
        return self.reading_channel

    def run(self):
        self.update_progress.emit(0)

        com = Com()
        com.set_com_port(self.machine_data.get_com_port())
        com.set_baud(self.machine_data.get_baud())
        self.update_progress.emit(10)

        if com.open_port() is False:
            self.machine_data.set_status('Error!!! Failed to Open Com Port')
            self.update_progress.emit(100)
            return

        self.update_progress.emit(40)
        data1, data2 = com.read_machine_output()
        self.update_progress.emit(50)

        com.close_port()
        self.update_progress.emit(60)

        if data1 is None or data2 is None:
            self.machine_data.set_status('Error!!! Cannot Read Data')
            self.update_progress.emit(100)
            return

        self.update_progress.emit(70)
        if self.reading_channel == READING_CHANNEL_COW_LOW:
            self.machine_data.set_cow_low_reading1(data1)
            self.machine_data.set_cow_low_reading2(data2)
        elif self.reading_channel == READING_CHANNEL_COW_HIGH:
            self.machine_data.set_cow_high_reading1(data1)
            self.machine_data.set_cow_high_reading2(data2)
        elif self.reading_channel == READING_CHANNEL_BUF_LOW:
            self.machine_data.set_buf_low_reading1(data1)
            self.machine_data.set_buf_low_reading2(data2)
        elif self.reading_channel == READING_CHANNEL_BUF_HIGH:
            self.machine_data.set_buf_high_reading1(data1)
            self.machine_data.set_buf_high_reading2(data2)
        else:
            self.machine_data.set_water_reading1(data1)
            self.machine_data.set_water_reading2(data2)

        self.update_progress.emit(80)
        self.machine_data.set_status('Success!!! Data Read')
        self.update_progress.emit(100)
