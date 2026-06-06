from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app import models, schemas
from app.api import deps
from app.core import security

router = APIRouter()

# 1. API ĐĂNG KÝ TÀI KHOẢN MỚI
@router.post("/register", response_model=schemas.user.UserResponse)
def register_user(user_in: schemas.user.UserCreate, db: Session = Depends(deps.get_db)):
    # Kiểm tra email đã tồn tại chưa
    user_exist = db.query(models.User).filter(models.User.email == user_in.email).first()
    if user_exist:
        raise HTTPException(status_code=400, detail="Email này đã được đăng ký sử dụng")
    
    # Tạo user mới kèm mã hóa mật khẩu bảo mật
    db_user = models.User(
        email=user_in.email,
        username=user_in.email,
        full_name=user_in.full_name,
        hashed_password=security.get_password_hash(user_in.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# 2. API ĐĂNG NHẬP ĐỔI TOKEN (Dùng Form chuẩn của OAuth2 để tích hợp Swagger)
@router.post("/login")
def login_for_access_token(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends()
):
    # Khớp username truyền lên (Trong Form OAuth2, username chính là trường email)
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tài khoản hoặc mật khẩu không chính xác",
        )
    
    # Sinh mã token JWT dựa trên ID của user
    access_token = security.create_access_token(subject=user.id)
    return {"access_token": access_token, "token_type": "bearer"}