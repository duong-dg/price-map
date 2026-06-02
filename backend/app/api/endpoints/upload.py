import shutil
import uuid
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException

router = APIRouter()

# Thư mục lưu ảnh (nằm tại thư mục gốc của backend)
UPLOAD_DIR = Path("static/images")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Các định dạng ảnh cho phép
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

@router.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):
    # 1. Kiểm tra định dạng file
    file_extension = Path(file.filename).suffix.lower()
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400, 
            detail=f"Định dạng không được hỗ trợ. Chỉ cho phép: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    # 2. Tạo tên file ngẫu nhiên (tránh trùng lặp)
    new_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = UPLOAD_DIR / new_filename
    
    # 3. Lưu file
    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Lỗi khi lưu file trên server")
    
    # 4. Trả về URL để lưu vào DB
    # Đây là đường dẫn mà Frontend sẽ dùng để hiển thị ảnh
    return {"url": f"/static/images/{new_filename}"}