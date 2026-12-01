import getmac
from registry import Registry
from cryptography.fernet import Fernet, InvalidToken
import psutil
import wmi
import random
import hashlib


def get_cpu_id():
    processor_id = None
    try:
        c = wmi.WMI()
        for s in c.Win32_Processor():
            processor_id = s.ProcessorId
        return processor_id
    except Exception as e:
        return None


def get_bios_serial():
    try:
        c = wmi.WMI()
        bios = c.Win32_BIOS()[0]
        return bios.SerialNumber
    except Exception as e:
        return None


def get_motherboard_serial():
    try:
        c = wmi.WMI()
        baseboard = c.Win32_BaseBoard()[0]
        return baseboard.SerialNumber
    except Exception as e:
        return None


def get_mac_address():
    mac_address = None
    try:
        interface = psutil.net_if_addrs()
        for key in interface.keys():
            if 'Ethernet' in key or 'ethernet' in key:
                for snic in psutil.net_if_addrs()[key]:
                    if snic.family.name == 'AF_LINK':
                        mac_address = snic.address
                        if mac_address is not None:
                            mac_address = mac_address.replace('-', '')
                            mac_address = mac_address.upper()
                            break

        if mac_address is None:
            for key in interface.keys():
                if 'Wi-Fi' in key or 'WI-FI' in key:
                    for snic in psutil.net_if_addrs()[key]:
                        if snic.family.name == 'AF_LINK':
                            mac_address = snic.address
                            if mac_address is not None:
                                mac_address = mac_address.replace('-', '')
                                mac_address = mac_address.upper()
                                break
    except Exception as e:
        pass

    if mac_address is None:
        mac_address = 'FFFFFFFFFFFF'

    return mac_address


def get_random_number():
    return str(random.random())


def get_machine_signature():
    signature = ':'

    cpu_id = get_cpu_id()
    if cpu_id is not None and cpu_id != '':
        signature += cpu_id
    else:
        return (None, 1)

    signature += ':'

    bios_serial = get_bios_serial()
    if bios_serial is not None and bios_serial != '':
        signature += bios_serial
    else:
        return (None, 2)

    signature += ':'

    motherboard_serial = get_motherboard_serial()
    if motherboard_serial is not None and motherboard_serial != '':
        signature += motherboard_serial
    else:
        return (None, 3)

    signature += ':'

    mac_address = get_mac_address()
    if mac_address is not None and mac_address != '':
        signature += mac_address
    else:
        return (None, 4)

    signature += ':'

    random_num = get_random_number()
    if random_num is not None and random_num != '':
        signature += random_num
    else:
        return (None, 5)

    signature += ':'
    signature += '00'
    signature += ':'

    return (signature, 0)


def encrypt_data(key, data):
    if not key:
        return None
    try:
        fernet = Fernet(key)
        data = data.encode()
        encrypted_data = fernet.encrypt(data)
        encrypted_data = encrypted_data.decode()
        return encrypted_data
    except Exception as e:
        return None


def decrypt_data(key, encrypted_data):
    if not key:
        return None
    try:
        fernet = Fernet(key)
        encrypted_data = encrypted_data.encode()
        decrypted_data = fernet.decrypt(encrypted_data)
        decrypted_data = decrypted_data.decode()
        return decrypted_data
    except InvalidToken:
        return None
    except Exception as e:
        return None


def get_computer_id(comp_id=None):
    if comp_id is None:
        return '0000000000'
    try:
        h_hash = hashlib.new('sha1')
        h_hash.update(comp_id.encode())
        comp_id = str(int(h_hash.hexdigest(), base=16))[-10:]
    except Exception as e:
        return '0000000000'
    return comp_id


class License:
    def __init__(
        self,
        hive=None,
        key_path=None,
        key_1=None,
        key_2=None,
        cb_error=None,
        cb_success=None,
    ):
        self.enc_id = None
        self.enc_key = key_1
        self.dec_key = key_2
        self.cb_error = cb_error
        self.cb_success = cb_success
        self.registry = Registry(hive=hive, key_path=key_path)

    def open(self):
        machine_signature, error = get_machine_signature()
        if machine_signature is None or machine_signature == '':
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Cannot Read Machine Id: ' + str(error))
            return False

        self.enc_id = self.get_enc_reg_signature(machine_signature)
        return True

    def close(self):
        self.enc_id = None

    def get_encrypted_id(self):
        return self.enc_id

    def get_raw_signature(self, enc_signature):
        if enc_signature is None:
            return None
        return decrypt_data(self.dec_key, enc_signature)

    def get_raw_id(self, enc_id):
        if id is None:
            return None
        return decrypt_data(self.enc_key, enc_id)

    def get_raw_reg_signature(self):
        if self.registry is None:
            return None
        enc_signature = self.registry.get_reg_value('signature_1', 'id')
        return self.get_raw_signature(enc_signature)

    def get_enc_reg_signature(self, raw_signature):
        if raw_signature is None:
            return None
        return encrypt_data(self.enc_key, raw_signature)

    def set_enc_reg_signature(self, enc_signature):
        if self.registry is None:
            return False
        return self.registry.set_reg_value('signature_1', 'id', enc_signature)

    def set_raw_reg_signature(self, raw_signature):
        if raw_signature is None:
            return False
        enc_signature = encrypt_data(self.dec_key, raw_signature)
        if enc_signature is None:
            return False
        return self.set_enc_reg_signature(enc_signature)

    def get_reg_time_stamp(self):
        if self.registry is None:
            return None
        enc_time_stamp = self.registry.get_reg_value('signature_2', 'id')
        if enc_time_stamp is None:
            return None
        return decrypt_data(self.dec_key, enc_time_stamp)

    def set_reg_time_stamp(self):
        if self.registry is None:
            return False
        time_stamp = self.registry.get_reg_time_stamp('signature_1')
        if time_stamp is None:
            return False
        enc_time_stamp = encrypt_data(self.dec_key, time_stamp)
        self.registry.set_reg_value('signature_2', 'id', enc_time_stamp)
        return True

    def get_computer_id(self):
        machine_signature, error = get_machine_signature()
        if machine_signature is None or machine_signature == '':
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Cannot Read Machine Id: ' + str(error))
            return '0000000000'
        try:
            machine_signature = machine_signature.split(':')
            machine_signature = (
                machine_signature[1]
                + machine_signature[2]
                + machine_signature[3]
                + machine_signature[4]
            )
            return get_computer_id(machine_signature)
        except Exception as e:
            return '0000000000'

    def get_type_and_num_writes(self):
        lic_type = 'Limited'
        num_writes = '00'
        raw_signature = self.get_raw_reg_signature()
        if raw_signature is not None and raw_signature != '':
            raw_signature = raw_signature.split(':')
            if len(raw_signature) == 8:
                if raw_signature[6] == '99':
                    lic_type = 'Full'
                    num_writes = 'NA'
                    return (lic_type, num_writes)
                else:
                    lic_type = 'Limited'
                    num_writes = raw_signature[6]
        return (lic_type, num_writes)

    def register_signature(self, enc_id, enc_key):
        raw_id = self.get_raw_id(enc_id=enc_id)
        if raw_id is None or raw_id == '':
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid Identifier')
            return

        raw_key = self.get_raw_signature(enc_key)
        if raw_key is None or raw_key == '':
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid Key')
            return

        raw_id = raw_id.split(':')
        raw_key = raw_key.split(':')

        if len(raw_id) != 8:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid Identifier')
            return

        if len(raw_key) != 8:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid Key')
            return

        if (
            raw_id[1] != raw_key[1]
            or raw_id[2] != raw_key[2]
            or raw_id[3] != raw_key[3]
            or raw_id[4] != raw_key[4]
        ):
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid Key')
            return

        if raw_key[6].isdigit() is False:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid License Key')
            return

        if raw_key[6] != '99':
            if raw_id[5] != raw_key[5]:
                if self.cb_error is not None:
                    self.cb_error('Error!!!', 'License Key Expired')
                return

        if self.set_enc_reg_signature(enc_key) is False:
            if self.cb_error is not None:
                self.cb_error('1: Error!!!', 'Failed to Register License Key')
            return

        if self.set_reg_time_stamp() is False:
            if self.cb_error is not None:
                self.cb_error('2: Error!!!', 'Failed to Register License Key')
            return

        if raw_key[6] == '99':
            self.cb_success('Full', 'NA')
            return
        self.cb_success('Limited', raw_key[6])

    def is_license_valid(self, dec_cnt=False):
        if self.registry is None:
            return False

        dec_key = self.get_raw_reg_signature()
        if dec_key is None:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Cannot Read License Data')
            return False

        time_stamp_frm_os = self.registry.get_reg_time_stamp('signature_1')
        if time_stamp_frm_os is None:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Cannot Read License Data')
            return False

        time_stamp_frm_reg = self.get_reg_time_stamp()
        if time_stamp_frm_reg is None:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Cannot Read License Data')
            return False

        machine_signature, error = get_machine_signature()
        if machine_signature is None or machine_signature == '':
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Cannot Read Machine Id: ' + str(error))
            return False

        dec_key = dec_key.split(':')
        machine_signature = machine_signature.split(':')

        if len(dec_key) != 8:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid License Key')
            return False

        if len(machine_signature) != 8:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid Machine Id')
            return False

        if (
            dec_key[1] != machine_signature[1]
            or dec_key[2] != machine_signature[2]
            or dec_key[3] != machine_signature[3]
            or dec_key[4] != machine_signature[4]
        ):
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid License Key')
            return False

        if dec_key[6].isdigit() is False:
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'Invalid License Key')
            return False

        if dec_key[6] == '00':
            if self.cb_error is not None:
                self.cb_error('Error!!!', 'License Key Expired')
            return False

        if dec_key[6] != '99':
            if time_stamp_frm_reg != time_stamp_frm_os:
                if self.cb_error is not None:
                    self.cb_error('Error!!!', 'Invalid License Key')
                return False

            if dec_cnt is True:
                num_samples = int(dec_key[6])
                num_samples -= 1
                if num_samples < 0:
                    if self.cb_error is not None:
                        self.cb_error('Error!!!', 'Invalid License Key')
                    return False

                num_samples = dec_key[6] = f'{num_samples:02}'

                dec_key = (
                    ':' + dec_key[1]
                    + ':' + dec_key[2]
                    + ':' + dec_key[3]
                    + ':' + dec_key[4]
                    + ':' + dec_key[5]
                    + ':' + dec_key[6]
                    + ':'
                )

                if self.set_raw_reg_signature(dec_key) is False:
                    if self.cb_error is not None:
                        self.cb_error('Error!!!', 'Failed to Process License')
                    return False

                if self.set_reg_time_stamp() is False:
                    if self.cb_error is not None:
                        self.cb_error('3: Error!!!', 'Failed to Register License Key')
                    return False

                self.cb_success('Limited', num_samples)

        return True
