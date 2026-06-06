# backend/app/db/base.py
from app.db.base_class import Base

# Import TẤT CẢ các model của bạn ở đây. 
# Khi dòng này chạy, SQLAlchemy sẽ tự động đọc cấu trúc các class này.
# Import tập trung từ app.models (chính là file __init__.py cổng chung của mình)
from app.models import User, Location, PriceReport, Interaction, Province, District, Ward