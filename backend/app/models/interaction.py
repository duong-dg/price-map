from sqlalchemy import Column, Integer, String, ForeignKey
from .database import Base

class Interaction(Base):
    __tablename__ = "interactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    price_report_id = Column(Integer, ForeignKey("price_reports.id"))
    # type: 'LIKE' (Đúng giá), 'DELICIOUS' (Đồ ăn ngon)
    type = Column(String, nullable=False)