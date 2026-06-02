from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Nhớ dùng cổng 5433 như chúng ta đã cấu hình cho Docker lúc nãy
SQLALCHEMY_DATABASE_URL = "postgresql://admin:your_secure_password@localhost:5433/pricemap_local"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency để các API mượn và trả DB session sau khi dùng xong
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
