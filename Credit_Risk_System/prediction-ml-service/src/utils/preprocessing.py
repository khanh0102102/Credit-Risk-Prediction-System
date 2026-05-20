import pickle
import numpy as np
import os
from src.config import settings

class DataPreprocessor:
    def __init__(self):
        scaler_path = os.path.join(settings.MODELS_DIR, "scaler_manual.pkl")
        self.scaler = self._load_pickle(scaler_path)

    def _load_pickle(self, path: str):
        try:
            with open(path, 'rb') as f:
                return pickle.load(f)
        except FileNotFoundError:
            print(f"[CẢNH BÁO] Không tìm thấy file {path}.")
            return None

    def preprocess_input(self, raw_data: dict) -> np.ndarray:
        # Sắp xếp đúng thứ tự 7 biến lúc huấn luyện
        features = np.array([[
            raw_data['loan_amnt'],
            raw_data['annual_inc'],
            raw_data['dti'],
            raw_data['installment'],
            raw_data['int_rate'],
            raw_data['emp_length'],
            raw_data['revol_util']
        ]])

        # Thực hiện chuẩn hóa Toán học (X - Mean) / Std
        if self.scaler:
            mean = self.scaler['mean']
            std = self.scaler['std']
            features = (features - mean) / std
            
        return features