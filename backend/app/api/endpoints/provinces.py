import os
import shutil
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app.db.database import get_db
from app import models

# Khởi tạo router (không cần ghi prefix ở đây, tí nữa ra file main gộp sau)
router = APIRouter()

UPLOAD_DIR = "static/provinces"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/provinces/{province_id}/upload-image")
def upload_province_image(
    province_id: str, 
    file: UploadFile = File(...), 
    db: Session = Depends(get_db)
):
    province = db.query(models.Province).filter(models.Province.id == province_id).first()
    if not province:
        raise HTTPException(status_code=404, detail="Không tìm thấy tỉnh thành")

    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File tải lên phải là hình ảnh")

    file_extension = os.path.splitext(file.filename)[1]
    filename = f"{province_id}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    province.image_url = f"/static/provinces/{filename}"
    db.commit()
    db.refresh(province)

    return {
        "status": "success",
        "message": f"Đã tải ảnh lên cho tỉnh {province.name}",
        "image_url": province.image_url
    }