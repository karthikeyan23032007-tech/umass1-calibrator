class MachineData:
    def __init__(self):
        self.status = ''
        self.error = None
        self.com_port = 'COM1'
        self.baud = 1180

        self.data1 = None
        self.data2 = None
        self.data3 = None
        self.data4 = None

        self.wtr_reading1 = 0
        self.wtr_reading2 = 0

        self.cow_fat_low = 0.0
        self.cow_snf_low = 0.0
        self.cow_low_reading1 = 0
        self.cow_low_reading2 = 0

        self.cow_fat_high = 0.0
        self.cow_snf_high = 0.0
        self.cow_high_reading1 = 0
        self.cow_high_reading2 = 0

        self.buf_fat_low = 0.0
        self.buf_snf_low = 0.0
        self.buf_low_reading1 = 0
        self.buf_low_reading2 = 0

        self.buf_fat_high = 0.0
        self.buf_snf_high = 0.0
        self.buf_high_reading1 = 0
        self.buf_high_reading2 = 0

        self.pass1 = 0
        self.pass2 = 0
        self.pass3 = 0

        self.c_const1 = None
        self.c_const2 = None
        self.c_const3 = None
        self.c_const4 = None
        self.c_const5 = None
        self.c_const6 = None

        self.m_const1 = None
        self.m_const2 = None
        self.m_const3 = None
        self.m_const4 = None
        self.m_const5 = None
        self.m_const6 = None

        self.b_const1 = None
        self.b_const2 = None
        self.b_const3 = None
        self.b_const4 = None
        self.b_const5 = None
        self.b_const6 = None

        self.crc = None

    def get_status(self):
        return self.status

    def set_status(self, status):
        self.status = status

    def get_error(self):
        return self.error

    def set_error(self, error):
        self.error = error

    def get_com_port(self):
        return self.com_port

    def set_com_port(self, port):
        self.com_port = port

    def get_baud(self):
        return self.baud

    def set_baud(self, baud):
        self.baud = baud

    def set_data(self, data1, data2, data3, data4):
        self.data1 = data1
        self.data2 = data2
        self.data3 = data3
        self.data4 = data4

    def get_data(self):
        return (self.data1, self.data2, self.data3, self.data4)

    def set_water_reading1(self, reading):
        self.wtr_reading1 = reading

    def set_water_reading2(self, reading):
        self.wtr_reading2 = reading

    def get_water_reading1(self):
        return self.wtr_reading1

    def get_water_reading2(self):
        return self.wtr_reading2

    def set_cow_fat_low(self, fat):
        self.cow_fat_low = fat

    def get_cow_fat_low(self):
        return self.cow_fat_low

    def set_cow_snf_low(self, fat):
        self.cow_snf_low = fat

    def get_cow_snf_low(self):
        return self.cow_snf_low

    def set_cow_low_reading1(self, reading):
        self.cow_low_reading1 = reading

    def set_cow_low_reading2(self, reading):
        self.cow_low_reading2 = reading

    def get_cow_low_reading1(self):
        return self.cow_low_reading1

    def get_cow_low_reading2(self):
        return self.cow_low_reading2

    def set_cow_fat_high(self, fat):
        self.cow_fat_high = fat

    def get_cow_fat_high(self):
        return self.cow_fat_high

    def set_cow_snf_high(self, fat):
        self.cow_snf_high = fat

    def get_cow_snf_high(self):
        return self.cow_snf_high

    def set_cow_high_reading1(self, reading):
        self.cow_high_reading1 = reading

    def set_cow_high_reading2(self, reading):
        self.cow_high_reading2 = reading

    def get_cow_high_reading1(self):
        return self.cow_high_reading1

    def get_cow_high_reading2(self):
        return self.cow_high_reading2

    def set_buf_fat_low(self, fat):
        self.buf_fat_low = fat

    def get_buf_fat_low(self):
        return self.buf_fat_low

    def set_buf_snf_low(self, fat):
        self.buf_snf_low = fat

    def get_buf_snf_low(self):
        return self.buf_snf_low

    def set_buf_low_reading1(self, reading):
        self.buf_low_reading1 = reading

    def set_buf_low_reading2(self, reading):
        self.buf_low_reading2 = reading

    def get_buf_low_reading1(self):
        return self.buf_low_reading1

    def get_buf_low_reading2(self):
        return self.buf_low_reading2

    def set_buf_fat_high(self, fat):
        self.buf_fat_high = fat

    def get_buf_fat_high(self):
        return self.buf_fat_high

    def set_buf_snf_high(self, fat):
        self.buf_snf_high = fat

    def get_buf_snf_high(self):
        return self.buf_snf_high

    def set_buf_high_reading1(self, reading):
        self.buf_high_reading1 = reading

    def set_buf_high_reading2(self, reading):
        self.buf_high_reading2 = reading

    def get_buf_high_reading1(self):
        return self.buf_high_reading1

    def get_buf_high_reading2(self):
        return self.buf_high_reading2

    def set_password1(self, password=0):
        self.pass1 = password

    def set_password2(self, password=0):
        self.pass2 = password

    def set_password3(self, password=0):
        self.pass3 = password

    def get_password(self):
        return (self.pass1, self.pass2, self.pass3)

    def set_cow_milk_consts(self, const1=0, const2=0, const3=0, const4=0, const5=0, const6=0):
        self.c_const1 = int(const1 * 100).to_bytes(4, 'big')
        self.c_const2 = int(const2 * 100).to_bytes(4, 'big')
        self.c_const3 = int(const3 * 100).to_bytes(4, 'big')
        self.c_const4 = int(const4 * 100).to_bytes(4, 'big')
        self.c_const5 = int(const5 * 10000).to_bytes(4, 'big')
        self.c_const6 = int(const6 * 10000).to_bytes(4, 'big')

    def get_cow_milk_consts(self):
        return (self.c_const1, self.c_const2, self.c_const3, self.c_const4, self.c_const5, self.c_const6)

    def set_mixed_milk_consts(self, const1=0, const2=0, const3=0, const4=0, const5=0, const6=0):
        self.m_const1 = int(const1 * 100).to_bytes(4, 'big')
        self.m_const2 = int(const2 * 100).to_bytes(4, 'big')
        self.m_const3 = int(const3 * 100).to_bytes(4, 'big')
        self.m_const4 = int(const4 * 100).to_bytes(4, 'big')
        self.m_const5 = int(const5 * 10000).to_bytes(4, 'big')
        self.m_const6 = int(const6 * 10000).to_bytes(4, 'big')

    def get_mixed_milk_consts(self):
        return (self.m_const1, self.m_const2, self.m_const3, self.m_const4, self.m_const5, self.m_const6)

    def set_buffalo_milk_consts(self, const1=0, const2=0, const3=0, const4=0, const5=0, const6=0):
        self.b_const1 = int(const1 * 100).to_bytes(4, 'big')
        self.b_const2 = int(const2 * 100).to_bytes(4, 'big')
        self.b_const3 = int(const3 * 100).to_bytes(4, 'big')
        self.b_const4 = int(const4 * 100).to_bytes(4, 'big')
        self.b_const5 = int(const5 * 10000).to_bytes(4, 'big')
        self.b_const6 = int(const6 * 10000).to_bytes(4, 'big')

    def get_buffalo_milk_consts(self):
        return (self.b_const1, self.b_const2, self.b_const3, self.b_const4, self.b_const5, self.b_const6)

    def calculate_crc(self):
        crc = self.pass1
        crc += self.pass2
        crc += self.pass3

        crc += self.c_const1[0]
        crc += self.c_const1[1]
        crc += self.c_const1[2]
        crc += self.c_const1[3]

        crc += self.c_const2[0]
        crc += self.c_const2[1]
        crc += self.c_const2[2]
        crc += self.c_const2[3]

        crc += self.c_const3[0]
        crc += self.c_const3[1]
        crc += self.c_const3[2]
        crc += self.c_const3[3]

        crc += self.c_const4[0]
        crc += self.c_const4[1]
        crc += self.c_const4[2]
        crc += self.c_const4[3]

        crc += self.c_const5[0]
        crc += self.c_const5[1]
        crc += self.c_const5[2]
        crc += self.c_const5[3]

        crc += self.c_const6[0]
        crc += self.c_const6[1]
        crc += self.c_const6[2]
        crc += self.c_const6[3]

        crc += self.m_const1[0]
        crc += self.m_const1[1]
        crc += self.m_const1[2]
        crc += self.m_const1[3]

        crc += self.m_const2[0]
        crc += self.m_const2[1]
        crc += self.m_const2[2]
        crc += self.m_const2[3]

        crc += self.m_const3[0]
        crc += self.m_const3[1]
        crc += self.m_const3[2]
        crc += self.m_const3[3]

        crc += self.m_const4[0]
        crc += self.m_const4[1]
        crc += self.m_const4[2]
        crc += self.m_const4[3]

        crc += self.m_const5[0]
        crc += self.m_const5[1]
        crc += self.m_const5[2]
        crc += self.m_const5[3]

        crc += self.m_const6[0]
        crc += self.m_const6[1]
        crc += self.m_const6[2]
        crc += self.m_const6[3]

        crc += self.b_const1[0]
        crc += self.b_const1[1]
        crc += self.b_const1[2]
        crc += self.b_const1[3]

        crc += self.b_const2[0]
        crc += self.b_const2[1]
        crc += self.b_const2[2]
        crc += self.b_const2[3]

        crc += self.b_const3[0]
        crc += self.b_const3[1]
        crc += self.b_const3[2]
        crc += self.b_const3[3]

        crc += self.b_const4[0]
        crc += self.b_const4[1]
        crc += self.b_const4[2]
        crc += self.b_const4[3]

        crc += self.b_const5[0]
        crc += self.b_const5[1]
        crc += self.b_const5[2]
        crc += self.b_const5[3]

        crc += self.b_const6[0]
        crc += self.b_const6[1]
        crc += self.b_const6[2]
        crc += self.b_const6[3]

        self.crc = int(crc).to_bytes(2, 'big')

    def get_crc(self):
        return (self.crc[0], self.crc[1])
