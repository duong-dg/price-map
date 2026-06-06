from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# ==========================================
# 1. BIỂU MẪU DANH MỤC HÀNH CHÍNH (Mới bổ sung để làm Dropdown)
# ==========================================
class WardResponse(BaseModel):
    id: str
    name: str
    district_id: str

    class Config:
        from_attributes = True

class DistrictResponse(BaseModel):
    id: str
    name: str
    province_id: str
    wards: List[WardResponse] = []  # Hỗ trợ nếu bác muốn gọi kèm Xã/Phường thuộc Huyện

    class Config:
        from_attributes = True

class ProvinceResponse(BaseModel):
    id: str
    name: str
    image_url: Optional[str] = None
    districts: List[DistrictResponse] = []  # Hỗ trợ nếu bác muốn gọi kèm Huyện thuộc Tỉnh

    class Config:
        from_attributes = True


# ==========================================
# 2. BIỂU MẪU GIÁ MÓN ĂN (Giữ nguyên gọn gàng của bác)
# ==========================================
class PriceReportBase(BaseModel):
    item_name: str
    price: int                  # Dùng int cho tiền VND gọn hơn float
    bill_image: Optional[str] = None

class PriceReportCreate(PriceReportBase):
    pass

class PriceReportResponse(PriceReportBase):
    id: int
    likes: int = 0
    dislikes: int = 0
    created_at: datetime

    class Config:
        from_attributes = True


# ==========================================
# 3. BIỂU MẪU ĐỊA ĐIỂM QUÁN (Đã nâng cấp hành chính)
# ==========================================
class LocationBase(BaseModel):
    name: str
    latitude: float
    longitude: float
    # Thay thế trường address cũ bằng các trường cấu trúc mới:
    street_address: str         # Số nhà, tên đường (bắt buộc)
    province_id: str            # Mã Tỉnh/Thành (ví dụ: "48")
    district_id: str            # Mã Quận/Huyện
    ward_id: str                # Mã Xã/Phường

class LocationCreate(LocationBase):
    prices: List[PriceReportCreate] = []

class LocationResponse(LocationBase):
    id: int
    full_address: Optional[str] = None  # Trả về chuỗi địa chỉ gộp đầy đủ cho Frontend hiển thị luôn
    created_at: datetime
    prices: List[PriceReportResponse] = []

    # Bác có thể mở rộng thêm nếu muốn trả về object Tỉnh/Huyện/Xã chi tiết
    # province: Optional[ProvinceResponse] = None
    # district: Optional[DistrictResponse] = None
    # ward: Optional[WardResponse] = None

    class Config:
        from_attributes = True