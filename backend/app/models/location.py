from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    street_address = Column(String, nullable=False)  # Nâng cấp địa chỉ chi tiết
    full_address = Column(String, nullable=False)    # Địa chỉ gộp đầy đủ
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Các khóa ngoại liên kết hành chính mới
    province_id = Column(String, ForeignKey("provinces.id"), nullable=False)
    district_id = Column(String, ForeignKey("districts.id"), nullable=False)
    ward_id = Column(String, ForeignKey("wards.id"), nullable=False)
    
    # Khóa ngoại user cũ (đổi nullable=False để bắt buộc địa điểm phải có người đăng)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Định nghĩa quan hệ bằng String tránh lỗi import vòng lặp
    province = relationship("Province", back_populates="locations")
    district = relationship("District", back_populates="locations")
    ward = relationship("Ward", back_populates="locations")
    
    owner = relationship("User", back_populates="locations")
    
    # Giữ nguyên cấu trúc tự động xóa hóa đơn kèm theo của bác
    prices = relationship("PriceReport", back_populates="location", cascade="all, delete-orphan")