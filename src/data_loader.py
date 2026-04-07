import os
import pandas as pd
import wfdb
from src.config import RAW_DATA_DIR

def load_metadata():
    path = os.path.join(RAW_DATA_DIR, 'metadata.csv')
    return pd.read_csv(path)

def load_ecg_record(patient_id):
    """
    Đọc file wfdb. Trả về signals (numpy array) và tên các leads.
    Áp dụng Try-Except để kiểm toán (Data Audit - Bước 1)
    """
    record_path = os.path.join(RAW_DATA_DIR, 'files', str(patient_id), str(patient_id))
    try:
        record = wfdb.rdrecord(record_path)
        return record.p_signal, record.sig_name
    except Exception as e:
        print(f"[Cảnh báo] Lỗi đọc dữ liệu bệnh nhân {patient_id}: {e}")
        return None, None