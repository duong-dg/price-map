from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# Schema cho Giá món
class PriceReportBase(BaseModel):
    item_name: str
    price: float
    bill_image: Optional[str] = None

class PriceReportCreate(PriceReportBase):
    pass

class PriceReportResponse(PriceReportBase):
    id: int
    likes: int
    dislikes: int
    created_at: datetime

    class Config:
        from_attributes = True

# Schema cho Địa điểm quán
class LocationBase(BaseModel):
    name: str
    address: Optional[str] = None
    latitude: float
    longitude: float

class LocationCreate(LocationBase):
    # Khi tạo quán mới, cho phép đính kèm luôn giá của món ăn đầu tiên
    prices: List[PriceReportCreate] = []

class LocationResponse(LocationBase):
    id: int
    created_at: datetime
    prices: List[PriceReportResponse] = []

    class Config:
        from_attributes = True
