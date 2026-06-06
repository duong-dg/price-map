from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    price_report_id = Column(Integer, ForeignKey("price_reports.id"), nullable=False)
    type = Column(String, nullable=False)  # 'LIKE' hoặc 'DISLIKE'

    price_report = relationship("PriceReport", back_populates="interactions")