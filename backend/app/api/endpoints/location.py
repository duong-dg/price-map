from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api import deps
from app.crud import location as crud_location
from app.schemas.location import LocationCreate # Import schema mới

router = APIRouter()

# API lấy danh sách (Đã làm ở Sprint trước)
@router.get("/locations")
def read_locations(db: Session = Depends(deps.get_db)):
    locations = crud_location.get_locations(db)
    return locations

# SỬA LẠI HÀM POST: 
@router.post("/locations")
def create_new_location(
    location_in: LocationCreate, 
    db: Session = Depends(deps.get_db)
):
    try:
        # Gọi hàm lưu dưới CRUD
        new_loc = crud_location.create_location(db, location_in=location_in)
        
        # Trả về trực tiếp object model vừa lấy được, FastAPI + Pydantic sẽ tự map mảng prices sang JSON
        return new_loc 
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Lỗi khi lưu dữ liệu: {str(e)}")