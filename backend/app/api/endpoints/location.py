from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api import deps
from app.crud import location as crud_location
from app.schemas.location import LocationCreate

router = APIRouter()

@router.get("/locations")
def read_locations(db: Session = Depends(deps.get_db)):
    return crud_location.get_locations(db)

# ĐÃ CẬP NHẬT: Ép buộc đăng nhập để lấy user_id
@router.post("/locations")
def create_new_location(
    location_in: LocationCreate, 
    db: Session = Depends(deps.get_db),
    current_user = Depends(deps.get_current_user)  # <-- Ép check Token JWT ở đây
):
    try:
        # Truyền user_id của người đang đăng nhập xuống tầng CRUD
        new_loc = crud_location.create_location(db, location_in=location_in, user_id=current_user.id)
        return new_loc 
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Lỗi khi lưu dữ liệu: {str(e)}")