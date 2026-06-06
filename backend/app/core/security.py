from datetime import datetime, timedelta
from typing import Any, Union
import jwt
import bcrypt  # Đảm bảo bác đã cài: pip install bcrypt

# Cấu hình bảo mật
SECRET_KEY = "SIEUMATKHAU_CUAGIANG_PRICE_MAP_PROJECT_2026" 
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7 

def verify_password(plain_password: str, hashed_password: str) -> bool:
    # bcrypt.checkpw cần encode về bytes
    pw_bytes = plain_password[:72].encode('utf-8')
    hashed_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(pw_bytes, hashed_bytes)

def get_password_hash(password: str) -> str:
    # bcrypt.hashpw cần encode về bytes
    pw_bytes = password[:72].encode('utf-8')
    # Sinh salt và hash
    hashed = bcrypt.hashpw(pw_bytes, bcrypt.gensalt())
    return hashed.decode('utf-8')

def create_access_token(subject: Union[str, Any]) -> str:
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt