import pandas as pd
import os
import sys
sys.path.append(os.path.abspath(os.path.join('src')))  # Đảm bảo thư mục src đã được thêm vào sys.path  
from src.data_loader import load_metadata, load_ecg_record
from src.preprocess import apply_bandpass_filter, get_average_beat
from src.features import extract_morphology_features
from src.config import TARGET_LEADS

def run_data_pipeline():
    metadata = load_metadata()
    features_list = []
    failed_ids = []
    
    for idx, row in metadata.iterrows():
        pid = row['patient_id']
        signals, lead_names = load_ecg_record(pid)
        
        if signals is None:
            failed_ids.append(pid)
            continue
            
        patient_features = {'patient_id': pid}
        
        # Chỉ xử lý các chuyển đạo quan trọng (V1, V2, V3)
        for lead in TARGET_LEADS:
            if lead in lead_names:
                lead_idx = lead_names.index(lead)
                sig_1d = signals[:, lead_idx]
                
                # 1. Tiền xử lý
                clean_sig = apply_bandpass_filter(sig_1d)
                avg_beat = get_average_beat(clean_sig)
                
                # 2. Trích xuất
                if avg_beat is not None:
                    feats = extract_morphology_features(avg_beat)
                    # Gán tên cột theo Lead (VD: st_slope_V1)
                    for k, v in feats.items():
                        patient_features[f'{k}_{lead}'] = v
                        
        features_list.append(patient_features)
        
    # Chuyển thành DataFrame và Join với Metadata
    df_features = pd.DataFrame(features_list)
    df_final = pd.merge(metadata, df_features, on='patient_id', how='inner')
    
    # In ra danh sách lỗi (Kiểm toán PDF Bước 1)
    print(f"Tổng số ca lỗi không đọc được: {len(failed_ids)}")
    print(f"Danh sách ID lỗi: {failed_ids}")
    
    return df_final