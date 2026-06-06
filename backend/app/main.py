from typing import List
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

# Import các schema cần thiết
from app.schemas.location import LocationCreate, LocationResponse
from app.schemas.user import UserCreate, UserResponse  # Import thêm schema User mới tạo

from app.api.endpoints import upload
from app.api.endpoints import provinces
from app.api.endpoints import auth  # Import router auth mới làm ở bước trước
from app.api import deps            # Import deps để lấy get_current_user kiểm tra login

from app.db.base import Base
from app.db.database import engine, get_db
from app.crud import location as crud_location

# Khởi tạo bảng tự động nếu chưa có
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bản Đồ Giá Thực Tế API", version="1.0")

# Cấu hình CORS cho Frontend kết nối ổn định
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Khai báo các folder tĩnh và tích hợp router vệ tinh
app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(upload.router, prefix="/api/v1")
app.include_router(provinces.router, prefix="/api/v1")

# 🚀 ĐĂNG KÝ CỤM API XÁC THỰC NGƯỜI DÙNG (MỚI BỔ SUNG)
# Cụm này sẽ tạo ra 2 endpoint: /api/v1/auth/register và /api/v1/auth/login trên Swagger
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Xác thực người dùng"])


# =================================================================
# CỤM API ĐỊA ĐIỂM QUÁN ĂN (TAGS ĐỂ PHÂN LOẠI SWAGGER CHO ĐẸP)
# =================================================================

# API LẤY DANH SÁCH ĐỊA ĐIỂM KÈM GIÁ (Giữ nguyên không cần login, ai cũng xem được)
@app.get("/api/v1/locations", response_model=List[LocationResponse], tags=["Địa điểm quán ăn"])
def get_all_locations(db: Session = Depends(get_db)):
    return crud_location.get_locations(db)


# API ĐĂNG ĐỊA ĐIỂM MỚI KÈM GIÁ (ĐÃ ÉP LOGIN QUA DEPENDENCY)
@app.post("/api/v1/locations", response_model=LocationResponse, status_code=201, tags=["Địa điểm quán ăn"])
def create_location(
    location_data: LocationCreate, 
    db: Session = Depends(get_db),
    current_user = Depends(deps.get_current_user)  # <-- Bắt buộc găm Token trên header mới cho qua
):
    try:
        # Truyền thêm tham số user_id của người dùng hiện tại xuống tầng CRUD
        return crud_location.create_location(db, location_in=location_data, user_id=current_user.id)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Lỗi khi lưu dữ liệu: {str(e)}")