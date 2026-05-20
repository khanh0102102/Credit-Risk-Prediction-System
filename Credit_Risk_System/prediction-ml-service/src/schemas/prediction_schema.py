from pydantic import BaseModel, Field

class LoanApplication(BaseModel):
    loan_amnt: float = Field(..., gt=0, description="Số tiền vay")
    annual_inc: float = Field(..., gt=0, description="Thu nhập hàng năm")
    dti: float = Field(..., ge=0, description="Tỷ lệ nợ trên thu nhập")
    installment: float = Field(..., gt=0, description="Khoản trả góp hàng tháng")
    int_rate: float = Field(..., gt=0, description="Lãi suất (%)")
    emp_length: float = Field(..., ge=0, description="Thâm niên công tác (năm)")
    revol_util: float = Field(..., ge=0, description="Tỷ lệ sử dụng thẻ tín dụng (%)")

class PredictionResponse(BaseModel):
    status: str
    prediction_code: int
    risk_status: str
    bad_debt_probability_percent: float
    advice: str