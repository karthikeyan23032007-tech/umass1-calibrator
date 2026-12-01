from winreg import *
import datetime


class Registry:
    def __init__(self, hive=HKEY_CURRENT_USER, key_path='SOFTWARE\\UMA\\'):
        self.hive = hive
        self.key_path = key_path

    def get_reg_value(self, key, sub_key):
        try:
            registry_key = OpenKey(self.hive, self.key_path + key, 0, KEY_READ)
            value, regtype = QueryValueEx(registry_key, sub_key)
            CloseKey(registry_key)
            return value
        except OSError as e:
            return None

    def set_reg_value(self, key, sub_key, value):
        try:
            CreateKey(self.hive, self.key_path + key)
            registry_key = OpenKey(self.hive, self.key_path + key, 0, KEY_WRITE)
            SetValueEx(registry_key, sub_key, 0, REG_SZ, value)
            CloseKey(registry_key)
            return True
        except OSError as e:
            return False

    def get_reg_time_stamp(self, key):
        try:
            with OpenKeyEx(self.hive, self.key_path + key, 0, KEY_READ) as key:
                _, _, last_modified_timestamp_nanoseconds = QueryInfoKey(key)
                return str(last_modified_timestamp_nanoseconds)
        except OSError as e:
            return None
