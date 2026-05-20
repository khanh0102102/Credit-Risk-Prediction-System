import os

class Settings:
    APP_NAME: str = "Credit Risk Prediction API"
    VERSION: str = "1.0.0"
    # Tự động lấy đường dẫn tuyệt đối đến thư mục models/
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    MODELS_DIR: str = os.path.join(BASE_DIR, "models")

settings = Settings()