import numpy as np
import numpy.linalg

CALIB_SUCCESS = 0
CALIB_INVALID_DATA = 1
CALIB_INVALID_HW_OP = 2
CALIB_INVALID_SAMPLE_DATA = 3


class CalibrationData:
    def __init__(
        self,
        water_op1=0,
        water_op2=0,
        cow_fat_low=0.0,
        cow_snf_low=0.0,
        cow_low_op1=0,
        cow_low_op2=0,
        cow_fat_high=0.0,
        cow_snf_high=0.0,
        cow_high_op1=0,
        cow_high_op2=0,
        buf_fat_low=0.0,
        buf_snf_low=0.0,
        buf_low_op1=0,
        buf_low_op2=0,
        buf_fat_high=0.0,
        buf_snf_high=0.0,
        buf_high_op1=0,
        buf_high_op2=0,
        three_sample=False,
        cb_update_progress=None,
    ):
        self.water_op1 = water_op1 - 10
        self.water_op2 = water_op2 - 10

        self.cow_fat_low = np.float32(cow_fat_low)
        self.cow_snf_low = np.float32(cow_snf_low)
        self.cow_low_op1 = cow_low_op1
        self.cow_low_op2 = cow_low_op2

        if three_sample is False:
            self.cow_fat_high = np.float32(cow_fat_high)
            self.cow_snf_high = np.float32(cow_snf_high)
            self.cow_high_op1 = cow_high_op1
            self.cow_high_op2 = cow_high_op2

            self.buf_fat_low = np.float32(buf_fat_low)
            self.buf_snf_low = np.float32(buf_snf_low)
            self.buf_low_op1 = buf_low_op1
            self.buf_low_op2 = buf_low_op2

        self.buf_fat_high = np.float32(buf_fat_high)
        self.buf_snf_high = np.float32(buf_snf_high)
        self.buf_high_op1 = buf_high_op1
        self.buf_high_op2 = buf_high_op2

        self.three_sample = three_sample

        self.c_const1 = 0.0
        self.c_const2 = 0.0
        self.c_const3 = 0.0
        self.c_const4 = 0.0

        self.m_const1 = 0.0
        self.m_const2 = 0.0
        self.m_const3 = 0.0
        self.m_const4 = 0.0

        self.b_const1 = 0.0
        self.b_const2 = 0.0
        self.b_const3 = 0.0
        self.b_const4 = 0.0

        self.update_progress = cb_update_progress
        self.update_progress(5)

    def calculate_data(self):
        if (
            self.water_op1 == 0
            or self.water_op2 == 0
            or self.cow_low_op1 == 0
            or self.cow_low_op2 == 0
            or self.buf_high_op1 == 0
            or self.buf_high_op2 == 0
        ):
            return CALIB_INVALID_HW_OP

        if self.three_sample is False:
            if (
                self.cow_high_op1 == 0
                or self.cow_high_op2 == 0
                or self.buf_low_op1 == 0
                or self.buf_low_op2 == 0
            ):
                return CALIB_INVALID_HW_OP

        if (
            self.cow_fat_low <= 0.0
            or self.cow_snf_low <= 0.0
            or self.buf_fat_high <= 0.0
            or self.buf_snf_high <= 0.0
        ):
            return CALIB_INVALID_SAMPLE_DATA

        if self.three_sample is False:
            if (
                self.cow_fat_high <= 0.0
                or self.cow_snf_high <= 0.0
                or self.buf_fat_low <= 0.0
                or self.buf_snf_low <= 0.0
            ):
                return CALIB_INVALID_SAMPLE_DATA

        self.update_progress(10)

        try:
            if self.three_sample is True:
                A = np.array([
                    [self.cow_snf_low, -self.cow_fat_low],
                    [self.buf_snf_high, -self.buf_fat_high],
                ])
                B1 = np.array([
                    self.cow_low_op1 - self.water_op1,
                    self.buf_high_op1 - self.water_op1,
                ])
                B2 = np.array([
                    self.cow_low_op2 - self.water_op2,
                    self.buf_high_op2 - self.water_op2,
                ])

                result = np.linalg.inv(A) @ B1
                const3 = np.float32(result.item(0))
                if const3 <= 0.0:
                    return CALIB_INVALID_DATA

                self.c_const3 = self.b_const3 = self.m_const3 = const3
                self.update_progress(20)

                result = np.linalg.inv(A) @ B2
                const4 = np.float32(result.item(0))
                if const4 <= 0.0:
                    return CALIB_INVALID_DATA

                self.c_const4 = self.b_const4 = self.m_const4 = const4
                self.update_progress(30)

                self.c_const1 = np.float32(
                    (self.c_const3 * self.cow_snf_low - (self.cow_low_op1 - self.water_op1))
                    / self.cow_fat_low
                )
                if self.c_const1 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(40)

                self.b_const1 = np.float32(
                    (self.m_const3 * self.buf_snf_high - (self.buf_high_op1 - self.water_op1))
                    / self.buf_fat_high
                )
                if self.b_const1 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(50)

                self.m_const1 = (self.c_const1 + self.b_const1) / 2
                if self.m_const1 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(60)

                self.c_const2 = np.float32(
                    (self.c_const4 * self.cow_snf_low - (self.cow_low_op2 - self.water_op2))
                    / self.cow_fat_low
                )
                if self.c_const2 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(70)

                self.b_const2 = np.float32(
                    (self.b_const4 * self.buf_snf_high - (self.buf_high_op2 - self.water_op2))
                    / self.buf_fat_high
                )
                if self.b_const2 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(80)

                self.m_const2 = (self.c_const2 + self.b_const2) / 2
                if self.m_const2 <= 0.0:
                    return CALIB_INVALID_DATA

                self.update_progress(90)
            else:
                A = np.array([
                    [self.cow_snf_low, -self.cow_fat_low],
                    [self.cow_snf_high, -self.cow_fat_high],
                ])
                B1 = np.array([
                    self.cow_low_op1 - self.water_op1,
                    self.cow_high_op1 - self.water_op1,
                ])
                B2 = np.array([
                    self.cow_low_op2 - self.water_op2,
                    self.cow_high_op2 - self.water_op2,
                ])

                result = np.linalg.inv(A) @ B1
                self.c_const3 = np.float32(result.item(0))
                if self.c_const3 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(25)

                result = np.linalg.inv(A) @ B2
                self.c_const4 = np.float32(result.item(0))
                if self.c_const4 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(35)

                avg_snf = (self.cow_snf_low + self.cow_snf_high) / 2
                avg_fat = (self.cow_fat_low + self.cow_fat_high) / 2
                avg_op1 = (self.cow_low_op1 + self.cow_high_op1) / 2
                avg_op2 = (self.cow_low_op2 + self.cow_high_op2) / 2

                self.c_const1 = np.float32(
                    (self.c_const3 * avg_snf - (avg_op1 - self.water_op1)) / avg_fat
                )
                if self.c_const1 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(45)

                self.c_const2 = np.float32(
                    (self.c_const4 * avg_snf - (avg_op2 - self.water_op2)) / avg_fat
                )
                if self.c_const2 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(50)

                A = np.array([
                    [self.buf_snf_low, -self.buf_fat_low],
                    [self.buf_snf_high, -self.buf_fat_high],
                ])
                B1 = np.array([
                    self.buf_low_op1 - self.water_op1,
                    self.buf_high_op1 - self.water_op1,
                ])
                B2 = np.array([
                    self.buf_low_op2 - self.water_op2,
                    self.buf_high_op2 - self.water_op2,
                ])

                result = np.linalg.inv(A) @ B1
                self.b_const3 = np.float32(result.item(0))
                if self.b_const3 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(55)

                result = np.linalg.inv(A) @ B2
                self.b_const4 = np.float32(result.item(0))
                if self.b_const4 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(60)

                avg_snf = (self.buf_snf_low + self.buf_snf_high) / 2
                avg_fat = (self.buf_fat_low + self.buf_fat_high) / 2
                avg_op1 = (self.buf_low_op1 + self.buf_high_op1) / 2
                avg_op2 = (self.buf_low_op2 + self.buf_high_op2) / 2

                self.b_const1 = np.float32(
                    (self.b_const3 * avg_snf - (avg_op1 - self.water_op1)) / avg_fat
                )
                if self.b_const1 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(65)

                self.b_const2 = np.float32(
                    (self.b_const4 * avg_snf - (avg_op2 - self.water_op2)) / avg_fat
                )
                if self.c_const2 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(70)

                avg_snf_low = (self.cow_snf_low + self.buf_snf_low) / 2
                avg_snf_high = (self.cow_snf_high + self.buf_snf_high) / 2
                avg_fat_low = (self.cow_fat_low + self.buf_fat_low) / 2
                avg_fat_high = (self.cow_fat_high + self.buf_fat_high) / 2
                avg_op1_low = (self.cow_low_op1 + self.buf_low_op1) / 2
                avg_op1_high = (self.cow_high_op1 + self.buf_high_op1) / 2
                avg_op2_low = (self.cow_low_op2 + self.buf_low_op2) / 2
                avg_op2_high = (self.cow_high_op2 + self.buf_high_op2) / 2

                A = np.array([
                    [avg_snf_low, -avg_fat_low],
                    [avg_snf_high, -avg_fat_high],
                ])
                B1 = np.array([
                    avg_op1_low - self.water_op1,
                    avg_op1_high - self.water_op1,
                ])
                B2 = np.array([
                    avg_op2_low - self.water_op2,
                    avg_op2_high - self.water_op2,
                ])

                result = np.linalg.inv(A) @ B1
                self.m_const3 = np.float32(result.item(0))
                if self.m_const3 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(75)

                result = np.linalg.inv(A) @ B2
                self.m_const4 = np.float32(result.item(0))
                if self.m_const4 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(80)

                avg_snf = (avg_snf_low + avg_snf_high) / 2
                avg_fat = (avg_fat_low + avg_fat_high) / 2
                avg_op1 = (avg_op1_low + avg_op1_high) / 2
                avg_op2 = (avg_op2_low + avg_op2_high) / 2

                self.m_const1 = np.float32(
                    (self.m_const3 * avg_snf - (avg_op1 - self.water_op1)) / avg_fat
                )
                if self.m_const1 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(85)

                self.m_const2 = np.float32(
                    (self.m_const4 * avg_snf - (avg_op2 - self.water_op2)) / avg_fat
                )
                if self.m_const2 <= 0.0:
                    return CALIB_INVALID_DATA
                self.update_progress(90)

            return CALIB_SUCCESS
        except numpy.linalg.LinAlgError as e:
            return CALIB_INVALID_DATA
        except ZeroDivisionError as e:
            return CALIB_INVALID_DATA
        except ArithmeticError as e:
            return CALIB_INVALID_DATA

    def get_cow_milk_consts(self):
        return (self.c_const1, self.c_const2, self.c_const3, self.c_const4, self.water_op1, self.water_op2)

    def get_mixed_milk_constants(self):
        return (self.m_const1, self.m_const2, self.m_const3, self.m_const4, self.water_op1, self.water_op2)

    def get_buffalo_milk_constants(self):
        return (self.b_const1, self.b_const2, self.b_const3, self.b_const4, self.water_op1, self.water_op2)
