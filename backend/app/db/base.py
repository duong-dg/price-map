# backend/app/db/base.py
from app.db.base_class import Base

# Import TẤT CẢ các model của bạn ở đây. 
# Khi dòng này chạy, SQLAlchemy sẽ tự động đọc cấu trúc các class này.
from app.models.location import User, Location, PriceReport, Interaction