import urllib.request
import json
import sys
from app.models import Province, District, Ward

# Kiểm tra đường dẫn import SessionLocal
try:
    from app.db.session import SessionLocal
except ImportError:
    try:
        from app.db.database import SessionLocal
    except ImportError:
        print("❌ Không tìm thấy SessionLocal. Vui lòng sửa lại dòng import dòng số 7 cho đúng file chứa cấu hình DB của bác nhé!")
        sys.exit(1)

# Sử dụng API chuyên dụng của cộng đồng, cực kỳ ổn định và không sợ chết link
URL_DATA = "https://provinces.open-api.vn/api/?depth=3"

def seed_administrative_divisions():
    db = SessionLocal()
    try:
        # 1. Kiểm tra xem dữ liệu đã có sẵn chưa để tránh trùng lặp
        if db.query(Province).count() > 0:
            print("⚠️ Dữ liệu hành chính đã có sẵn trong Database. Dừng script để tránh trùng lặp.")
            return

        print("🌐 Đang tải dữ liệu Tỉnh/Thành Việt Nam từ API công khai chuyên dụng...")
        req = urllib.request.Request(URL_DATA, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())

        print(f"📦 Đang xử lý dữ liệu ({len(data)} Tỉnh/Thành phố)...")
        
        provinces_to_add = []
        districts_to_add = []
        wards_to_add = []

        for p in data:
            # Tạo bản ghi Tỉnh/Thành (ép kiểu code từ số sang string cho khớp Model)
            province = Province(
                id=str(p["code"]),
                name=p["name"],
                image_url=None
            )
            provinces_to_add.append(province)

            # Duyệt qua các Quận/Huyện thuộc Tỉnh này
            for d in p.get("districts", []):
                district = District(
                    id=str(d["code"]),
                    name=d["name"],
                    province_id=str(p["code"])
                )
                districts_to_add.append(district)

                # Duyệt qua các Xã/Phường thuộc Huyện này
                for w in d.get("wards", []):
                    ward = Ward(
                        id=str(w["code"]),
                        name=w["name"],
                        district_id=str(d["code"])
                    )
                    wards_to_add.append(ward)

        # 2. Đẩy hàng loạt dữ liệu vào DB (Bulk Insert tối ưu tốc độ)
        print("🚀 Đang nạp Tỉnh/Thành vào Postgres...")
        db.bulk_save_objects(provinces_to_add)
        db.commit()

        print("🚀 Đang nạp Quận/Huyện vào Postgres...")
        db.bulk_save_objects(districts_to_add)
        db.commit()

        print("🚀 Đang nạp Xã/Phường vào Postgres...")
        db.bulk_save_objects(wards_to_add)
        db.commit()

        print("✅ THÀNH CÔNG! Đã đổ xong toàn bộ dữ liệu 63 Tỉnh/Thành, các Quận/Huyện và Xã/Phường!")

    except Exception as e:
        db.rollback()
        print(f"❌ Thất bại: Lỗi trong quá trình seed dữ liệu: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_administrative_divisions()