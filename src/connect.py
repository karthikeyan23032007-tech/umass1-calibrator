from PySide6.QtCore import QThread, Signal
from com import Com

CON_DUMMY_ADDR = 0


class ConnectWorker(QThread):
    update_progress = Signal(int)

    def __init__(self, data):
        QThread.__init__(self)
        self.machine_data = data

    def run(self):
        self.update_progress.emit(0)

        com = Com()
        com.set_com_port(self.machine_data.get_com_port())
        com.set_baud(self.machine_data.get_baud())
        self.update_progress.emit(20)

        if com.open_port() is False:
            self.machine_data.set_status('Error!!! Failed to Open Com Port')
            self.update_progress.emit(100)
            return

        self.update_progress.emit(40)
        addr = CON_DUMMY_ADDR
        data1, data2, data3, data4 = com.msg_read(addr=addr)
        self.update_progress.emit(60)

        com.close_port()
        self.update_progress.emit(80)

        self.machine_data.set_data(data1, data2, data3, data4)
        if data1 is None or data2 is None or data3 is None or data4 is None:
            self.machine_data.set_status('Error!!! Connection Failed')
        else:
            self.machine_data.set_status('Success!!! Connected')

        self.update_progress.emit(100)
