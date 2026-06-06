from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class PriceReport(Base):
    __tablename__ = "price_reports"

    id = Column(Integer, primary_key=True, index=True)
    # Giữ nguyên khóa ngoại có ondelete="CASCADE"
    location_id = Column(Integer, ForeignKey("locations.id", ondelete="CASCADE"), nullable=False)
    item_name = Column(String, index=True, nullable=False)
    price = Column(Float, nullable=False)
    bill_image = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    location = relationship("Location", back_populates="prices")
    
    # Giữ nguyên xóa tự động tương tác khi xóa hóa đơn
    interactions = relationship("Interaction", back_populates="price_report", cascade="all, delete-orphan")

    # Giữ nguyên 2 hàm đếm Like/Dislike động của bác
    @property
    def likes(self):
        return len([i for i in self.interactions if i.type == 'LIKE'])

    @property
    def dislikes(self):
        return len([i for i in self.interactions if i.type == 'DISLIKE'])