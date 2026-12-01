import serial
from serial.tools import list_ports

MSG_START_BYTE_ADDR = 0
MSG_START_BYTE_VAL = 3

MSG_MEM_TYPE_BYTE_ADDR = 1
MSG_MEM_TYPE_BYTE_VAL = 80

MSG_RW_BYTE_ADDR = 2
MSG_READ_BYTE_VAL = 82
MSG_WRITE_BYTE_VAL = 87

MSG_ADDR_H_BYTE_ADDR = 3
MSG_ADDR_L_BYTE_ADDR = 4

MSG_DATA1H_BYTE_ADDR = 5
MSG_DATA1L_BYTE_ADDR = 6

MSG_DATA2H_BYTE_ADDR = 7
MSG_DATA2L_BYTE_ADDR = 8

MSG_DATA3H_BYTE_ADDR = 9
MSG_DATA3L_BYTE_ADDR = 10

MSG_DATA4H_BYTE_ADDR = 11
MSG_DATA4L_BYTE_ADDR = 12

MSG_CRC_BYTE_ADDR = 13

MSG_END_BYTE_ADDR = 14
MSG_END_BYTE_VAL = 5

MSG_LEN = 15

MSG_EMPTY_BYTE_VAL = 32


def populate_com_ports():
    ports = list_ports.comports()
    com_ports = [port.device for port in ports]
    return com_ports


def hex_to_ascii(byte):
    byte_h = (byte & 0xF0) >> 4
    if 0 <= byte_h <= 9:
        byte_h += 48
    else:
        byte_h += 55

    byte_l = byte & 0x0F
    if 0 <= byte_l <= 9:
        byte_l += 48
    else:
        byte_l += 55

    return byte_h, byte_l


def ascii_to_hex(byte_h, byte_l):
    if 48 <= byte_h <= 57:
        byte_h -= 48
    else:
        byte_h -= 55

    if 48 <= byte_l <= 57:
        byte_l -= 48
    else:
        byte_l -= 55

    return (byte_h << 4) | byte_l


def calculate_crc(msg_buf):
    crc = MSG_START_BYTE_VAL
    for i in range(MSG_MEM_TYPE_BYTE_ADDR, MSG_CRC_BYTE_ADDR, 1):
        crc ^= msg_buf[i]
    return crc


class Com:
    def __init__(self, timeout=1):
        self.cur_port = 'COM1'
        self.baud = 1200
        self.timeout = timeout
        self.h_port = None

        self.lst_tx_msg = [MSG_EMPTY_BYTE_VAL] * MSG_LEN
        self.lst_tx_msg[MSG_START_BYTE_ADDR] = MSG_START_BYTE_VAL
        self.lst_tx_msg[MSG_MEM_TYPE_BYTE_ADDR] = MSG_MEM_TYPE_BYTE_VAL
        self.lst_tx_msg[MSG_END_BYTE_ADDR] = MSG_END_BYTE_VAL

        self.lst_rx_msg = [MSG_EMPTY_BYTE_VAL] * MSG_LEN

    def get_com_port(self):
        return self.cur_port

    def set_com_port(self, port):
        self.cur_port = port

    def get_baud(self):
        return self.baud

    def set_baud(self, baud=1200):
        self.baud = baud

    def close_port(self):
        if self.h_port is not None:
            if self.h_port.is_open is True:
                try:
                    self.h_port.close()
                except serial.SerialException as e:
                    pass
        self.h_port = None

    def open_port(self):
        self.close_port()
        try:
            self.h_port = serial.Serial(
                port=self.cur_port,
                baudrate=self.baud,
                bytesize=8,
                parity='N',
                stopbits=1,
                timeout=self.timeout,
            )
            return True
        except serial.SerialException as e:
            self.close_port()
            return False

    def msg_read(self, addr=255):
        self.lst_tx_msg[MSG_RW_BYTE_ADDR] = MSG_READ_BYTE_VAL

        byte_h, byte_l = hex_to_ascii(addr)
        self.lst_tx_msg[MSG_ADDR_H_BYTE_ADDR] = byte_h
        self.lst_tx_msg[MSG_ADDR_L_BYTE_ADDR] = byte_l

        self.lst_tx_msg[MSG_DATA1H_BYTE_ADDR] = MSG_EMPTY_BYTE_VAL
        self.lst_tx_msg[MSG_DATA1L_BYTE_ADDR] = MSG_EMPTY_BYTE_VAL

        self.lst_tx_msg[MSG_DATA2H_BYTE_ADDR] = MSG_EMPTY_BYTE_VAL
        self.lst_tx_msg[MSG_DATA2L_BYTE_ADDR] = MSG_EMPTY_BYTE_VAL

        self.lst_tx_msg[MSG_DATA3H_BYTE_ADDR] = MSG_EMPTY_BYTE_VAL
        self.lst_tx_msg[MSG_DATA3L_BYTE_ADDR] = MSG_EMPTY_BYTE_VAL

        self.lst_tx_msg[MSG_DATA4H_BYTE_ADDR] = MSG_EMPTY_BYTE_VAL
        self.lst_tx_msg[MSG_DATA4L_BYTE_ADDR] = MSG_EMPTY_BYTE_VAL

        self.lst_tx_msg[MSG_CRC_BYTE_ADDR] = calculate_crc(self.lst_tx_msg)

        self.h_port.write(bytes(self.lst_tx_msg))

        byte1 = None
        byte2 = None
        byte3 = None
        byte4 = None

        try:
            self.lst_rx_msg = list(self.h_port.read(MSG_LEN))

            if (
                len(self.lst_rx_msg) >= MSG_LEN
                and self.lst_rx_msg[MSG_START_BYTE_ADDR] == MSG_START_BYTE_VAL
                and self.lst_rx_msg[MSG_END_BYTE_ADDR] == MSG_END_BYTE_VAL
                and self.lst_rx_msg[MSG_CRC_BYTE_ADDR] == calculate_crc(self.lst_rx_msg)
            ):
                byte1 = ascii_to_hex(
                    self.lst_rx_msg[MSG_DATA1H_BYTE_ADDR],
                    self.lst_rx_msg[MSG_DATA1L_BYTE_ADDR],
                )
                byte2 = ascii_to_hex(
                    self.lst_rx_msg[MSG_DATA2H_BYTE_ADDR],
                    self.lst_rx_msg[MSG_DATA2L_BYTE_ADDR],
                )
                byte3 = ascii_to_hex(
                    self.lst_rx_msg[MSG_DATA3H_BYTE_ADDR],
                    self.lst_rx_msg[MSG_DATA3L_BYTE_ADDR],
                )
                byte4 = ascii_to_hex(
                    self.lst_rx_msg[MSG_DATA4H_BYTE_ADDR],
                    self.lst_rx_msg[MSG_DATA4L_BYTE_ADDR],
                )
        except serial.SerialException as e:
            return None, None, None, None

        return byte1, byte2, byte3, byte4

    def msg_write(self, addr, byte1, byte2, byte3, byte4):
        self.lst_tx_msg[MSG_RW_BYTE_ADDR] = MSG_WRITE_BYTE_VAL

        byte_h, byte_l = hex_to_ascii(addr)
        self.lst_tx_msg[MSG_ADDR_H_BYTE_ADDR] = byte_h
        self.lst_tx_msg[MSG_ADDR_L_BYTE_ADDR] = byte_l

        byte_h, byte_l = hex_to_ascii(byte1)
        self.lst_tx_msg[MSG_DATA1H_BYTE_ADDR] = byte_h
        self.lst_tx_msg[MSG_DATA1L_BYTE_ADDR] = byte_l

        byte_h, byte_l = hex_to_ascii(byte2)
        self.lst_tx_msg[MSG_DATA2H_BYTE_ADDR] = byte_h
        self.lst_tx_msg[MSG_DATA2L_BYTE_ADDR] = byte_l

        byte_h, byte_l = hex_to_ascii(byte3)
        self.lst_tx_msg[MSG_DATA3H_BYTE_ADDR] = byte_h
        self.lst_tx_msg[MSG_DATA3L_BYTE_ADDR] = byte_l

        byte_h, byte_l = hex_to_ascii(byte4)
        self.lst_tx_msg[MSG_DATA4H_BYTE_ADDR] = byte_h
        self.lst_tx_msg[MSG_DATA4L_BYTE_ADDR] = byte_l

        self.lst_tx_msg[MSG_CRC_BYTE_ADDR] = calculate_crc(self.lst_tx_msg)

        i = 0
        try:
            self.h_port.write(bytes(self.lst_tx_msg))
            self.lst_rx_msg = list(self.h_port.read(MSG_LEN))

            while i < MSG_LEN:
                if self.lst_tx_msg[i] != self.lst_rx_msg[i]:
                    break
                i += 1
        except serial.SerialException as e:
            return False

        if i == MSG_LEN:
            return True
        return False

    def read_machine_output(self):
        try:
            while True:
                data = self.h_port.read()
                if data != b'':
                    data = ord(data)
                if data == ord('('):
                    break

            while True:
                data = self.h_port.read()
                if data != b'':
                    data = ord(data)
                if data == ord(','):
                    break

            while True:
                data = self.h_port.read()
                if data != b'':
                    data = ord(data)
                if data == ord(','):
                    break

            output1 = 0
            while True:
                data = self.h_port.read()
                if data != b'':
                    data = ord(data)
                    if data == ord(','):
                        break
                    if ord('0') <= data <= ord('9'):
                        data -= 48
                    elif ord('A') <= data <= ord('F'):
                        data -= 55
                    output1 = (output1 << 4) | data

            output2 = 0
            while True:
                data = self.h_port.read()
                if data != b'':
                    data = ord(data)
                    if data == ord(','):
                        break
                    if ord('0') <= data <= ord('9'):
                        data -= 48
                    elif ord('A') <= data <= ord('F'):
                        data -= 55
                    output2 = (output2 << 4) | data

            return output1, output2
        except serial.SerialException as e:
            return None, None
