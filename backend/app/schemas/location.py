from pydantic import BaseModel, Field
from typing import List

# Cấu trúc dữ liệu nhập giá món ăn
class PriceReportCreate(BaseModel):
    item_name: str = Field(..., example="Cà phê muối")
    price: int = Field(..., gte=0, example=30000)

    # BẮT BUỘC PHẢI CÓ: Để Pydantic hiểu cách đọc từ bảng PriceReport của SQLAlchemy
    class Config:
        from_attributes = True  # Nếu bạn dùng Pydantic v1 thì đổi thành: orm_mode = True


# Cấu trúc dữ liệu gửi lên khi thêm một địa điểm mới kèm bảng giá
class LocationCreate(BaseModel):
    name: str = Field(..., example="Cà Phê Muối Chú Long")
    address: str = Field(..., example="123 Trần Hưng Đạo, Sơn Trà, Đà Nẵng")
    latitude: float = Field(..., example=16.068)
    longitude: float = Field(..., example=108.221)
    prices: List[PriceReportCreate] = []

    # BẮT BUỘC PHẢI CÓ: Để Pydantic tự động map mảng prices lồng nhau
    class Config:
        from_attributes = True  # Nếu bạn dùng Pydantic v1 thì đổi thành: orm_mode = True