def extract_morphology_features(average_beat):
    """
    average_beat: mảng 100 phần tử. Đỉnh R nằm ở index 40.
    1 mẫu = 10ms (vì FS=100Hz)
    """
    R_INDEX = 40
    
    # R + 60ms = index 40 + 6 = 46
    idx_r60 = R_INDEX + 6 
    
    # ST80 (Giả định là R + 140ms để khoảng cách là 80ms, chia cho 0.08s theo PDF)
    # Tức là index 40 + 14 = 54. Bạn cần verify lại định nghĩa này với team.
    idx_st80 = R_INDEX + 14 
    
    if idx_st80 < len(average_beat):
        v_r60 = average_beat[idx_r60]
        v_st80 = average_beat[idx_st80]
        
        # Tính Slope = delta_V / delta_T (mV/s)
        st_slope = (v_st80 - v_r60) / 0.08
    else:
        st_slope = None
        
    return {
        'st_slope': st_slope
    }