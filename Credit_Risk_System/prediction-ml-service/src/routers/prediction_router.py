from fastapi import APIRouter, HTTPException
from src.schemas.prediction_schema import LoanApplication, PredictionResponse
from src.services.prediction_service import PredictionService

router = APIRouter()

# Khởi tạo an toàn: Bắt lỗi để server không sập nếu thiếu file models
try:
    ml_service = PredictionService()
except Exception as e:
    print(f"[CRITICAL] Không thể khởi tạo AI Service: {str(e)}")
    ml_service = None

@router.post("/predict", response_model=PredictionResponse)
async def predict_risk(application: LoanApplication):
    if ml_service is None:
        raise HTTPException(status_code=500, detail="Hệ thống đang bảo trì: Mô hình AI chưa được nạp.")
    
    try:
        result = ml_service.predict(application.model_dump())
        if result.get("status") == "error":
            raise HTTPException(status_code=500, detail=result.get("message"))
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Lỗi hệ thống: {str(e)}")