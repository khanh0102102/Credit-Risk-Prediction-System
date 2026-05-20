import pickle
import os
from src.config import settings
from src.utils.preprocessing import DataPreprocessor

class PredictionService:
    def __init__(self):
        self.preprocessor = DataPreprocessor()
        model_path = os.path.join(settings.MODELS_DIR, "credit_xgboost.pkl")
        self.model = self._load_model(model_path)

    def _load_model(self, path: str):
        try:
            with open(path, 'rb') as f:
                return pickle.load(f)
        except FileNotFoundError:
            print(f"[LỖI] Không tìm thấy mô hình AI tại {path}")
            return None

    def predict(self, application_data: dict) -> dict:
        if not self.model:
            return {"status": "error", "message": "Chưa tải được mô hình AI"}

        # 1. Tiền xử lý
        processed_features = self.preprocessor.preprocess_input(application_data)

        # 2. Dự đoán xác suất nợ xấu (lấy giá trị ở cột thứ 1)
        prob = self.model.predict_proba(processed_features)[0][1]
        
        # 3. Phân loại ngưỡng (Nếu xác suất > 50% thì đánh dấu là nợ xấu)
        pred_code = 1 if prob > 0.5 else 0

        return {
            "status": "success",
            "prediction_code": pred_code,
            "risk_status": "RỦI RO CAO (NỢ XẤU)" if pred_code == 1 else "AN TOÀN (NỢ TỐT)",
            "bad_debt_probability_percent": round(prob * 100, 2),
            "advice": "TỪ CHỐI CHO VAY" if pred_code == 1 else "PHÊ DUYỆT KHOẢN VAY"
        }