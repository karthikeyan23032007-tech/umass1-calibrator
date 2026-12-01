import os
from PySide6.QtCore import QThread, Signal
from intelhex import IntelHex

BYTE_ADDR_COW_MILK_CONST1 = 0
BYTE_ADDR_COW_MILK_CONST2 = 4
BYTE_ADDR_COW_MILK_CONST3 = 8
BYTE_ADDR_COW_MILK_CONST4 = 12
BYTE_ADDR_COW_MILK_CONST5 = 16
BYTE_ADDR_COW_MILK_CONST6 = 20

BYTE_ADDR_MIXED_MILK_CONST1 = 24
BYTE_ADDR_MIXED_MILK_CONST2 = 28
BYTE_ADDR_MIXED_MILK_CONST3 = 32
BYTE_ADDR_MIXED_MILK_CONST4 = 36
BYTE_ADDR_MIXED_MILK_CONST5 = 40
BYTE_ADDR_MIXED_MILK_CONST6 = 44

BYTE_ADDR_BUFFALO_MILK_CONST1 = 48
BYTE_ADDR_BUFFALO_MILK_CONST2 = 52
BYTE_ADDR_BUFFALO_MILK_CONST3 = 56
BYTE_ADDR_BUFFALO_MILK_CONST4 = 60
BYTE_ADDR_BUFFALO_MILK_CONST5 = 64
BYTE_ADDR_BUFFALO_MILK_CONST6 = 68

BYTE_ADDR_COW_MILK_CONST1_COPY = 104
BYTE_ADDR_COW_MILK_CONST2_COPY = 108
BYTE_ADDR_COW_MILK_CONST3_COPY = 112
BYTE_ADDR_COW_MILK_CONST4_COPY = 116
BYTE_ADDR_COW_MILK_CONST5_COPY = 120
BYTE_ADDR_COW_MILK_CONST6_COPY = 124

BYTE_ADDR_MIXED_MILK_CONST1_COPY = 128
BYTE_ADDR_MIXED_MILK_CONST2_COPY = 132
BYTE_ADDR_MIXED_MILK_CONST3_COPY = 136
BYTE_ADDR_MIXED_MILK_CONST4_COPY = 140
BYTE_ADDR_MIXED_MILK_CONST5_COPY = 144
BYTE_ADDR_MIXED_MILK_CONST6_COPY = 148

BYTE_ADDR_BUFFALO_MILK_CONST1_COPY = 152
BYTE_ADDR_BUFFALO_MILK_CONST2_COPY = 156
BYTE_ADDR_BUFFALO_MILK_CONST3_COPY = 160
BYTE_ADDR_BUFFALO_MILK_CONST4_COPY = 164
BYTE_ADDR_BUFFALO_MILK_CONST5_COPY = 168
BYTE_ADDR_BUFFALO_MILK_CONST6_COPY = 172

BYTE_ADDR_PASSWORD = 244
BYTE_ADDR_CRC = 248
BYTE_ADDR_CRC_PASSWORD = 252


class DownloadCalibDataWorker(QThread):
    update_progress = Signal(int)

    def __init__(self, data=None):
        QThread.__init__(self)
        self.file_path = None
        self.machine_data = data
        self.file_data = [
            0, 0, 31, 163, 0, 0, 125, 108, 0, 0, 64, 215, 0, 0, 54, 117, 82, 16, 233, 64, 83, 9, 161, 32,
            0, 0, 99, 213, 0, 0, 156, 0, 0, 0, 98, 17, 0, 0, 70, 6, 82, 16, 233, 64, 83, 9, 161, 32,
            0, 0, 94, 55, 0, 0, 153, 121, 0, 0, 94, 49, 0, 0, 67, 248, 82, 16, 233, 64, 83, 9, 161, 32,
            48, 48, 49, 49, 50, 51, 54, 51, 49, 193, 48, 48, 49, 49, 50, 51, 54, 51, 49, 193, 1, 0, 1, 2,
            0, 0, 0, 0, 0, 0, 0, 0,
            0, 0, 31, 163, 0, 0, 125, 108, 0, 0, 64, 215, 0, 0, 54, 117, 82, 16, 233, 64, 83, 9, 161, 32,
            0, 0, 99, 213, 0, 0, 156, 0, 0, 0, 98, 17, 0, 0, 70, 6, 82, 16, 233, 64, 83, 9, 161, 32,
            0, 0, 94, 55, 0, 0, 153, 121, 0, 0, 94, 49, 0, 0, 67, 248, 82, 16, 233, 64, 83, 9, 161, 32,
            154, 25, 21, 36, 73, 252, 212, 142, 2, 49, 241, 77, 8, 1, 0, 0, 0, 0, 0, 0, 0, 8, 8, 8,
            0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 71, 95, 90, 35, 52, 42, 38, 22, 14, 25, 21, 36,
            0, 0, 0, 200, 3, 7, 80, 7, 80, 7, 80, 25, 21, 36, 4, 4, 11, 13, 13, 89, 17, 142, 17, 142, 11, 13, 13,
        ]

    def set_file_path(self, file_path=None):
        self.file_path = file_path

    def write_constant_data(self, ih=None, addr=0, data1=0, data2=0, data3=0, data4=0):
        ih[addr] = data1
        ih[addr + 1] = data2
        ih[addr + 2] = data3
        ih[addr + 3] = data4
        return True

    def read_constant_data(self, ih=None, addr=0):
        return (ih[addr], ih[addr + 1], ih[addr + 2], ih[addr + 3])

    def run(self):
        self.update_progress.emit(0)
        self.ih = IntelHex()

        if not self.file_path.endswith('.hex'):
            self.file_path = self.file_path + '.hex'

        if os.path.exists(self.file_path) is True:
            self.ih.loadhex(self.file_path)
        else:
            for i in range(0, len(self.file_data), 1):
                self.ih[i] = int(self.file_data[i])

        self.update_progress.emit(5)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_cow_milk_consts()
        cow_addrs = [
            (BYTE_ADDR_COW_MILK_CONST1, const1, 10),
            (BYTE_ADDR_COW_MILK_CONST2, const2, 15),
            (BYTE_ADDR_COW_MILK_CONST3, const3, 20),
            (BYTE_ADDR_COW_MILK_CONST4, const4, 25),
            (BYTE_ADDR_COW_MILK_CONST5, const5, 30),
            (BYTE_ADDR_COW_MILK_CONST6, const6, 35),
        ]
        for addr, c, prog in cow_addrs:
            if self.write_constant_data(ih=self.ih, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_mixed_milk_consts()
        mixed_addrs = [
            (BYTE_ADDR_MIXED_MILK_CONST1, const1, 40),
            (BYTE_ADDR_MIXED_MILK_CONST2, const2, 45),
            (BYTE_ADDR_MIXED_MILK_CONST3, const3, 50),
            (BYTE_ADDR_MIXED_MILK_CONST4, const4, 55),
            (BYTE_ADDR_MIXED_MILK_CONST5, const5, 60),
            (BYTE_ADDR_MIXED_MILK_CONST6, const6, 65),
        ]
        for addr, c, prog in mixed_addrs:
            if self.write_constant_data(ih=self.ih, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_buffalo_milk_consts()
        buf_addrs = [
            (BYTE_ADDR_BUFFALO_MILK_CONST1, const1, 70),
            (BYTE_ADDR_BUFFALO_MILK_CONST2, const2, 75),
            (BYTE_ADDR_BUFFALO_MILK_CONST3, const3, 80),
            (BYTE_ADDR_BUFFALO_MILK_CONST4, const4, 85),
            (BYTE_ADDR_BUFFALO_MILK_CONST5, const5, 90),
            (BYTE_ADDR_BUFFALO_MILK_CONST6, const6, 95),
        ]
        for addr, c, prog in buf_addrs:
            if self.write_constant_data(ih=self.ih, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_cow_milk_consts()
        cow_copy_addrs = [
            (BYTE_ADDR_COW_MILK_CONST1_COPY, const1, 99),
            (BYTE_ADDR_COW_MILK_CONST2_COPY, const2, 0),
            (BYTE_ADDR_COW_MILK_CONST3_COPY, const3, 5),
            (BYTE_ADDR_COW_MILK_CONST4_COPY, const4, 10),
            (BYTE_ADDR_COW_MILK_CONST5_COPY, const5, 15),
            (BYTE_ADDR_COW_MILK_CONST6_COPY, const6, 20),
        ]
        for addr, c, prog in cow_copy_addrs:
            if self.write_constant_data(ih=self.ih, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_mixed_milk_consts()
        mixed_copy_addrs = [
            (BYTE_ADDR_MIXED_MILK_CONST1_COPY, const1, 25),
            (BYTE_ADDR_MIXED_MILK_CONST2_COPY, const2, 30),
            (BYTE_ADDR_MIXED_MILK_CONST3_COPY, const3, 35),
            (BYTE_ADDR_MIXED_MILK_CONST4_COPY, const4, 40),
            (BYTE_ADDR_MIXED_MILK_CONST5_COPY, const5, 45),
            (BYTE_ADDR_MIXED_MILK_CONST6_COPY, const6, 50),
        ]
        for addr, c, prog in mixed_copy_addrs:
            if self.write_constant_data(ih=self.ih, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        const1, const2, const3, const4, const5, const6 = self.machine_data.get_buffalo_milk_consts()
        buf_copy_addrs = [
            (BYTE_ADDR_BUFFALO_MILK_CONST1_COPY, const1, 55),
            (BYTE_ADDR_BUFFALO_MILK_CONST2_COPY, const2, 60),
            (BYTE_ADDR_BUFFALO_MILK_CONST3_COPY, const3, 65),
            (BYTE_ADDR_BUFFALO_MILK_CONST4_COPY, const4, 70),
            (BYTE_ADDR_BUFFALO_MILK_CONST5_COPY, const5, 75),
            (BYTE_ADDR_BUFFALO_MILK_CONST6_COPY, const6, 80),
        ]
        for addr, c, prog in buf_copy_addrs:
            if self.write_constant_data(ih=self.ih, addr=addr, data1=c[0], data2=c[1], data3=c[2], data4=c[3]) is False:
                return
            self.update_progress.emit(prog)

        passwd1, passwd2, passwd3 = self.machine_data.get_password()
        crc_h, crc_l = self.machine_data.get_crc()

        data1, data2, data3, data4 = self.read_constant_data(ih=self.ih, addr=BYTE_ADDR_PASSWORD)
        if data1 is None or data2 is None or data3 is None or data4 is None:
            return
        self.update_progress.emit(85)

        if self.write_constant_data(ih=self.ih, addr=BYTE_ADDR_PASSWORD, data1=data1, data2=passwd1, data3=passwd2, data4=passwd3) is False:
            return
        self.update_progress.emit(90)

        data1, data2, data3, data4 = self.read_constant_data(ih=self.ih, addr=BYTE_ADDR_CRC)
        if data1 is None or data2 is None or data3 is None or data4 is None:
            return
        self.update_progress.emit(95)

        if self.write_constant_data(ih=self.ih, addr=BYTE_ADDR_CRC, data1=data1, data2=crc_h, data3=crc_l, data4=crc_h) is False:
            return
        self.update_progress.emit(96)

        if self.write_constant_data(ih=self.ih, addr=BYTE_ADDR_CRC_PASSWORD, data1=crc_l, data2=passwd1, data3=passwd2, data4=passwd3) is False:
            return
        self.update_progress.emit(97)

        if not self.file_path.endswith('.hex'):
            self.file_path = self.file_path + '.hex'
        self.ih.write_hex_file(self.file_path)

        self.machine_data.set_status('Success!!! Download done')
        self.update_progress.emit(100)
