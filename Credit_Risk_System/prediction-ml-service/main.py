from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routers import prediction_router
from src.config import settings

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

# Chống lỗi CORS khi Client Web (cổng 3000) gọi sang API (cổng 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prediction_router.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Hệ thống AI Đánh giá Rủi ro đã khởi động thành công!"}