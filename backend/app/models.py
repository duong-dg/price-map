from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)        # Tên quán: Cafe Góc Phố, Cơm tấm 3G...
    address = Column(String, nullable=True)                  # Địa chỉ dạng chữ
    latitude = Column(Float, nullable=False)                 # Tọa độ Vĩ độ
    longitude = Column(Float, nullable=False)                # Tọa độ Kinh độ
    created_at = Column(DateTime, default=datetime.utcnow)

    # Quan hệ 1 quán ăn có nhiều bài báo giá món
    prices = relationship("PriceReport", back_populates="location")

class PriceReport(Base):
    __tablename__ = "price_reports"

    id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False)
    item_name = Column(String, index=True, nullable=False)   # Tên món: Cafe sữa, Cơm sườn chả...
    price = Column(Float, nullable=False)                    # Giá tiền thực tế
    bill_image = Column(String, nullable=True)               # Link ảnh hóa đơn (tạm thời để trống)
    likes = Column(Integer, default=0)                       # Lượt vote "Đúng giá"
    dislikes = Column(Integer, default=0)                    # Lượt vote "Sai giá"
    created_at = Column(DateTime, default=datetime.utcnow)

    location = relationship("Location", back_populates="prices")
