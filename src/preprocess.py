import numpy as np
from scipy.signal import butter, filtfilt
import neurokit2 as nk
from src.config import FS, FILTER_ORDER, LOW_CUT, HIGH_CUT, PRE_R_SAMPLES, POST_R_SAMPLES

def apply_bandpass_filter(signal_1d):
    nyq = 0.5 * FS
    b, a = butter(N=FILTER_ORDER, Wn=[LOW_CUT/nyq, HIGH_CUT/nyq], btype='band')
    return filtfilt(b, a, signal_1d) # Dùng filtfilt để tránh trễ pha

def get_average_beat(filtered_signal):
    # Tìm đỉnh R
    _, rpeaks_dict = nk.ecg_peaks(filtered_signal, sampling_rate=FS)
    r_peaks = rpeaks_dict['ECG_R_Peaks']
    
    beats = []
    for r in r_peaks:
        if r - PRE_R_SAMPLES >= 0 and r + POST_R_SAMPLES < len(filtered_signal):
            beats.append(filtered_signal[r - PRE_R_SAMPLES : r + POST_R_SAMPLES])
            
    if len(beats) == 0:
        return None
    
    return np.mean(beats, axis=0) # Trả về mảng 100 mẫu