import os
from src.pipeline import run_data_pipeline
from src.config import PROCESSED_DATA_DIR

if __name__ == '__main__':
    print("Bắt đầu xử lý dữ liệu ECG Brugada...")
    df_final = run_data_pipeline()
    
    # Lưu kết quả
    os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
    out_path = os.path.join(PROCESSED_DATA_DIR, 'brugada_features_final.csv')
    df_final.to_csv(out_path, index=False)
    
    print(f"Đã xử lý xong! File lưu tại: {out_path}")