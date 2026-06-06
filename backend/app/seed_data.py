import httpx
from sqlalchemy.orm import Session
from app.db.database import SessionLocal # Đường dẫn tới Session của bạn
from app import models

# Nguồn dữ liệu JSON chuẩn cây thư mục Tỉnh -> Huyện -> Xã của VN
DATA_URL = "https://raw.githubusercontent.com/kenzouno1/Vietnam-Address-Data/master/data.json"

def seed_vietnam_addresses():
    db: Session = SessionLocal()
    
    # Kiểm tra nếu có data rồi thì dừng, tránh trùng lặp
    if db.query(models.Province).first():
        print("Dữ liệu hành chính đã có sẵn!")
        db.close()
        return

    print("Đang tải dữ liệu từ GitHub...")
    try:
        response = httpx.get(DATA_URL)
        provinces_data = response.json()
    except Exception as e:
        print(f"Lỗi tải dữ liệu: {e}")
        db.close()
        return

    # Danh sách ảnh đại diện cho các tỉnh nổi bật để hiện slider ở Frontend
    province_images = {
        "48": "https://images.unsplash.com/photo-1555939594-58d7cb561ad1", # Đà Nẵng
        "49": "https://images.unsplash.com/photo-1528127269322-539801943592", # Quảng Nam
        "79": "https://images.unsplash.com/photo-1509060464153-44667396260f", # TP.HCM
        "01": "https://images.unsplash.com/photo-1505993497084-6d2ab4858e9a", # Hà Nội
        "46": "https://images.unsplash.com/photo-1571842797431-455bc51749da", # Thừa Thiên Huế
    }

    print("Đang ghi vào Postgres...")
    try:
        for p in provinces_data:
            p_id = p["Id"]
            db_province = models.Province(
                id=p_id,
                name=p["Name"],
                image_url=province_images.get(p_id, "https://images.unsplash.com/photo-1507525428034-b723cf961d3e") # Ảnh mặc định
            )
            db.add(db_province)

            for d in p.get("Districts", []):
                db_district = models.District(id=d["Id"], name=d["Name"], province_id=p_id)
                db.add(db_district)

                for w in d.get("Wards", []):
                    db_ward = models.Ward(id=w["Id"], name=w["Name"], district_id=d["Id"])
                    db.add(db_ward)
        
        db.commit()
        print("🎉 Đã nạp thành công dữ liệu Tỉnh/Huyện/Xã!")
    except Exception as e:
        db.rollback()
        print(f"❌ Lỗi: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_vietnam_addresses()