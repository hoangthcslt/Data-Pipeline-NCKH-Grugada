import os

# --- PATHS ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_DIR = os.path.join(BASE_DIR, 'data', 'raw')
PROCESSED_DATA_DIR = os.path.join(BASE_DIR, 'data', 'processed')

# --- SIGNAL PROCESSING SETTINGS ---
FS = 100                 # Tần số lấy mẫu (Hz)
FILTER_ORDER = 3         # AHA Guideline
LOW_CUT = 0.5            # Tần số cắt dưới (Hz)
HIGH_CUT = 40.0          # Tần số cắt trên (Hz)

# --- BEAT AVERAGING SETTINGS ---
PRE_R_SAMPLES = 40       # 400ms trước đỉnh R
POST_R_SAMPLES = 60      # 600ms sau đỉnh R
TOTAL_SAMPLES = 100

# --- LEADS CẦN PHÂN TÍCH (Cho Brugada) ---
TARGET_LEADS = ['V1', 'V2', 'V3']