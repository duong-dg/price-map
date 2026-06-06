from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from app.db.base_class import Base

# 1. BẢNG USER (Quản lý đăng nhập)
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Quan hệ: Một user có thể đăng nhiều địa điểm báo giá
    locations = relationship("Location", back_populates="creator")


# 2. CÁC BẢNG DANH MỤC HÀNH CHÍNH (Dữ liệu chuẩn Việt Nam)
class Province(Base):
    __tablename__ = "provinces"
    id = Column(String, primary_key=True)  # Mã tỉnh (ví dụ: "48" cho Đà Nẵng)
    name = Column(String, nullable=False)  # Tên tỉnh (Đà Nẵng)
    image_url = Column(String, nullable=True)  # Ảnh của tỉnh để hiện ở Frontend

    districts = relationship("District", back_populates="province")
    locations = relationship("Location", back_populates="province")


class District(Base):
    __tablename__ = "districts"
    id = Column(String, primary_key=True)  # Mã quận huyện
    name = Column(String, nullable=False)
    province_id = Column(String, ForeignKey("provinces.id"))

    province = relationship("Province", back_populates="districts")
    wards = relationship("Ward", back_populates="district")
    locations = relationship("Location", back_populates="district")


class Ward(Base):
    __tablename__ = "wards"
    id = Column(String, primary_key=True)  # Mã xã phường
    name = Column(String, nullable=False)
    district_id = Column(String, ForeignKey("districts.id"))

    district = relationship("District", back_populates="wards")
    locations = relationship("Location", back_populates="ward")


# 3. BẢNG LOCATION (Nâng cấp liên kết địa chỉ rõ ràng)
class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)  # Tên quán/địa điểm
    
    # Địa chỉ chi tiết do người dùng nhập (Ví dụ: "Số 12 An Thượng 3")
    street_address = Column(String, nullable=False) 
    # Địa chỉ đầy đủ gộp tự động
    full_address = Column(String, nullable=False)   

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Khóa ngoại liên kết Đơn vị hành chính
    province_id = Column(String, ForeignKey("provinces.id"), nullable=False)
    district_id = Column(String, ForeignKey("districts.id"), nullable=False)
    ward_id = Column(String, ForeignKey("wards.id"), nullable=False)

    # Khóa ngoại liên kết Người đăng bài (Bắt buộc đăng nhập)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Relationships
    province = relationship("Province", back_populates="locations")
    district = relationship("District", back_populates="locations")
    ward = relationship("Ward", back_populates="locations")
    creator = relationship("User", back_populates="locations")
    prices = relationship("PriceReport", back_populates="location")


# 4. BẢNG PRICE REPORT (Lưu hóa đơn)
class PriceReport(Base):
    __tablename__ = "price_reports"

    id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("locations.id"))
    item_name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    bill_image = Column(String, nullable=True)  # Đường dẫn ảnh hóa đơn
    created_at = Column(DateTime, default=datetime.utcnow)

    location = relationship("Location", back_populates="prices")