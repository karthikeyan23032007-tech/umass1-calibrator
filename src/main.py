import sys
from winreg import HKEY_CURRENT_USER
from umass1mpw_app import UMASS1MPWApp

APP_TYPE = 'UMASS1MPW'
APP_VERSION = 'v1.2'

APP_HIVE = HKEY_CURRENT_USER
APP_KEY_PATH = 'SOFTWARE\\UMASS1MPW\\'
APP_ICON_PATH = '.\\icon\\key.ico'

APP_KEY_1_11 = b'QMg='
APP_KEY_1_9 = b'CNPW'
APP_KEY_1_5 = b'6a-o'
APP_KEY_1_2 = b'12gF'
APP_KEY_1_10 = b'1iK6'
APP_KEY_1_6 = b'dbzK'
APP_KEY_1_3 = b'LwFU'
APP_KEY_1_1 = b'WmS5'
APP_KEY_1_7 = b'eMb3'
APP_KEY_1_4 = b'XBAR'
APP_KEY_1_8 = b'kubn'

APP_KEY_2_7 = b'LdpT'
APP_KEY_2_4 = b'_fcm'
APP_KEY_2_9 = b'eaqz'
APP_KEY_2_1 = b'JDdM'
APP_KEY_2_11 = b'rPM='
APP_KEY_2_2 = b'IpQ3'
APP_KEY_2_6 = b'1nFL'
APP_KEY_2_3 = b'YGzX'
APP_KEY_2_5 = b'osBV'
APP_KEY_2_8 = b'tYK2'
APP_KEY_2_10 = b'R-W5'

if __name__ == '__main__':
    key1 = (
        APP_KEY_1_1 + APP_KEY_1_2 + APP_KEY_1_3 + APP_KEY_1_4
        + APP_KEY_1_5 + APP_KEY_1_6 + APP_KEY_1_7 + APP_KEY_1_8
        + APP_KEY_1_9 + APP_KEY_1_10 + APP_KEY_1_11
    )
    key2 = (
        APP_KEY_2_1 + APP_KEY_2_2 + APP_KEY_2_3 + APP_KEY_2_4
        + APP_KEY_2_5 + APP_KEY_2_6 + APP_KEY_2_7 + APP_KEY_2_8
        + APP_KEY_2_9 + APP_KEY_2_10 + APP_KEY_2_11
    )
    app = UMASS1MPWApp(
        args=sys.argv,
        type=APP_TYPE,
        version=APP_VERSION,
        hive=APP_HIVE,
        key_path=APP_KEY_PATH,
        icon=APP_ICON_PATH,
        enc_key1=key1,
        enc_key2=key2,
    )
    app.run()
