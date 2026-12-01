from PySide6.QtCore import QThread, Signal
from com import Com

WRITE_ADDR_COW_MILK_CONST1 = 0
WRITE_ADDR_COW_MILK_CONST2 = 4
WRITE_ADDR_COW_MILK_CONST3 = 8
WRITE_ADDR_COW_MILK_CONST4 = 12
WRITE_ADDR_COW_MILK_CONST5 = 16
WRITE_ADDR_COW_MILK_CONST6 = 20

WRITE_ADDR_MIXED_MILK_CONST1 = 24
WRITE_ADDR_MIXED_MILK_CONST2 = 28
WRITE_ADDR_MIXED_MILK_CONST3 = 32
WRITE_ADDR_MIXED_MILK_CONST4 = 36
WRITE_ADDR_MIXED_MILK_CONST5 = 40
WRITE_ADDR_MIXED_MILK_CONST6 = 44

WRITE_ADDR_BUFFALO_MILK_CONST1 = 48
WRITE_ADDR_BUFFALO_MILK_CONST2 = 52
WRITE_ADDR_BUFFALO_MILK_CONST3 = 56
WRITE_ADDR_BUFFALO_MILK_CONST4 = 60
WRITE_ADDR_BUFFALO_MILK_CONST5 = 64
WRITE_ADDR_BUFFALO_MILK_CONST6 = 68

WRITE_ADDR_COW_MILK_CONST1_COPY = 104
WRITE_ADDR_COW_MILK_CONST2_COPY = 108
WRITE_ADDR_COW_MILK_CONST3_COPY = 112
WRITE_ADDR_COW_MILK_CONST4_COPY = 116
WRITE_ADDR_COW_MILK_CONST5_COPY = 120
WRITE_ADDR_COW_MILK_CONST6_COPY = 124

WRITE_ADDR_MIXED_MILK_CONST1_COPY = 128
WRITE_ADDR_MIXED_MILK_CONST2_COPY = 132
WRITE_ADDR_MIXED_MILK_CONST3_COPY = 136
WRITE_ADDR_MIXED_MILK_CONST4_COPY = 140
WRITE_ADDR_MIXED_MILK_CONST5_COPY = 144
WRITE_ADDR_MIXED_MILK_CONST6_COPY = 148

WRITE_ADDR_BUFFALO_MILK_CONST1_COPY = 152
WRITE_ADDR_BUFFALO_MILK_CONST2_COPY = 156
WRITE_ADDR_BUFFALO_MILK_CONST3_COPY = 160
WRITE_ADDR_BUFFALO_MILK_CONST4_COPY = 164
WRITE_ADDR_BUFFALO_MILK_CONST5_COPY = 168
WRITE_ADDR_BUFFALO_MILK_CONST6_COPY = 172

WRITE_ADDR_PASSWORD = 244
WRITE_ADDR_CRC = 248
WRITE_ADDR_CRC_PASSWORD = 252


class WriteCalibDataWorker(QThread):
    update_progress = Signal(int)

    def __init__(self, data):
        QThread.__init__(self)
        self.machine_data = data

    def write_constant_data(self, com=None, addr=0, data1=0, data2=0, data3=0, data4=0):
        if com.open_port() is False:
            self.machine_data.set_status('Error!!! Failed to Open Com Port')
            self.update_progress.emit(100)
            return False

        if com.msg_write(addr=addr, byte1=data1, byte2=data2, byte3=data3, byte4=data4) is False:
            com.close_port()
            self.update_progress.emit(100)
            self.machine_data.set_status('Error!!! Writing Data Failed')
            return False

        com.close_port()
        return True

    def read_constant_data(self, com=None, addr=0):
        if com.open_port() is False:
            self.machine_data.set_status('Error!!! Failed to Open Com Port')
            self.update_progress.emit(100)
            return False

        data1, data2, data3, data4 = com.msg_read(addr=addr)
        if data1 is None or data2 is None or data3 is None or data4 is None:
            com.close_port()
            self.update_progress.emit(100)
            self.machine_data.set_status('Error!!! Writing Data Failed')
            return (data1, data2, data3, data4)

        com.close_port()
        return (data1, data2, data3, data4)

    def run(self):
        self.update_progress.emit(0)

        com = Com()
        com.set_com_port(self.machine_data.get_com_port())
        com.set_baud(self.machine_data.get_baud())
        self.update_progress.emit(5)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_cow_milk_consts()
        cow_addrs = [
            (WRITE_ADDR_COW_MILK_CONST1, const1, 10),
            (WRITE_ADDR_COW_MILK_CONST2, const2, 15),
            (WRITE_ADDR_COW_MILK_CONST3, const3, 20),
            (WRITE_ADDR_COW_MILK_CONST4, const4, 25),
            (WRITE_ADDR_COW_MILK_CONST5, const5, 30),
            (WRITE_ADDR_COW_MILK_CONST6, const6, 35),
        ]
        for addr, c, prog in cow_addrs:
            if self.write_constant_data(com=com, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_mixed_milk_consts()
        mixed_addrs = [
            (WRITE_ADDR_MIXED_MILK_CONST1, const1, 40),
            (WRITE_ADDR_MIXED_MILK_CONST2, const2, 45),
            (WRITE_ADDR_MIXED_MILK_CONST3, const3, 50),
            (WRITE_ADDR_MIXED_MILK_CONST4, const4, 55),
            (WRITE_ADDR_MIXED_MILK_CONST5, const5, 60),
            (WRITE_ADDR_MIXED_MILK_CONST6, const6, 65),
        ]
        for addr, c, prog in mixed_addrs:
            if self.write_constant_data(com=com, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_buffalo_milk_consts()
        buf_addrs = [
            (WRITE_ADDR_BUFFALO_MILK_CONST1, const1, 70),
            (WRITE_ADDR_BUFFALO_MILK_CONST2, const2, 75),
            (WRITE_ADDR_BUFFALO_MILK_CONST3, const3, 80),
            (WRITE_ADDR_BUFFALO_MILK_CONST4, const4, 85),
            (WRITE_ADDR_BUFFALO_MILK_CONST5, const5, 90),
            (WRITE_ADDR_BUFFALO_MILK_CONST6, const6, 95),
        ]
        for addr, c, prog in buf_addrs:
            if self.write_constant_data(com=com, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_cow_milk_consts()
        cow_copy_addrs = [
            (WRITE_ADDR_COW_MILK_CONST1_COPY, const1, 99),
            (WRITE_ADDR_COW_MILK_CONST2_COPY, const2, 0),
            (WRITE_ADDR_COW_MILK_CONST3_COPY, const3, 5),
            (WRITE_ADDR_COW_MILK_CONST4_COPY, const4, 10),
            (WRITE_ADDR_COW_MILK_CONST5_COPY, const5, 15),
            (WRITE_ADDR_COW_MILK_CONST6_COPY, const6, 20),
        ]
        for addr, c, prog in cow_copy_addrs:
            if self.write_constant_data(com=com, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_mixed_milk_consts()
        mixed_copy_addrs = [
            (WRITE_ADDR_MIXED_MILK_CONST1_COPY, const1, 25),
            (WRITE_ADDR_MIXED_MILK_CONST2_COPY, const2, 30),
            (WRITE_ADDR_MIXED_MILK_CONST3_COPY, const3, 35),
            (WRITE_ADDR_MIXED_MILK_CONST4_COPY, const4, 40),
            (WRITE_ADDR_MIXED_MILK_CONST5_COPY, const5, 45),
            (WRITE_ADDR_MIXED_MILK_CONST6_COPY, const6, 50),
        ]
        for addr, c, prog in mixed_copy_addrs:
            if self.write_constant_data(com=com, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_buffalo_milk_consts()
        buf_copy_addrs = [
            (WRITE_ADDR_BUFFALO_MILK_CONST1_COPY, const1, 55),
            (WRITE_ADDR_BUFFALO_MILK_CONST2_COPY, const2, 60),
            (WRITE_ADDR_BUFFALO_MILK_CONST3_COPY, const3, 65),
            (WRITE_ADDR_BUFFALO_MILK_CONST4_COPY, const4, 70),
            (WRITE_ADDR_BUFFALO_MILK_CONST5_COPY, const5, 75),
            (WRITE_ADDR_BUFFALO_MILK_CONST6_COPY, const6, 80),
        ]
        for addr, c, prog in buf_copy_addrs:
            if self.write_constant_data(com=com, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        passwd1, passwd2, passwd3 = self.machine_data.get_password()
        crc_h, crc_l = self.machine_data.get_crc()

        data1, data2, data3, data4 = self.read_constant_data(com=com, addr=WRITE_ADDR_PASSWORD)
        if data1 is None or data2 is None or data3 is None or data4 is None:
            return
        self.update_progress.emit(85)

        if self.write_constant_data(com=com, addr=WRITE_ADDR_PASSWORD, data1=data1, data2=passwd1, data3=passwd2, data4=passwd3) is False:
            return
        self.update_progress.emit(90)

        data1, data2, data3, data4 = self.read_constant_data(com=com, addr=WRITE_ADDR_CRC)
        if data1 is None or data2 is None or data3 is None or data4 is None:
            return
        self.update_progress.emit(95)

        if self.write_constant_data(com=com, addr=WRITE_ADDR_CRC, data1=data1, data2=crc_h, data3=crc_l, data4=crc_h) is False:
            return
        self.update_progress.emit(96)

        if self.write_constant_data(com=com, addr=WRITE_ADDR_CRC_PASSWORD, data1=crc_l, data2=passwd1, data3=passwd2, data4=passwd3) is False:
            return
        self.update_progress.emit(97)

        self.machine_data.set_status('Success!!! Write done')
        self.update_progress.emit(100)
