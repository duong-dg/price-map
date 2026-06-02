from sqlalchemy.orm import Session, joinedload  # Nhập thêm joinedload để ép nạp bảng con
from app.models.location import Location, PriceReport
from app.schemas.location import LocationCreate

# Hàm lấy danh sách địa điểm (Nên dùng joinedload ở đây luôn để tối ưu tốc độ kéo dữ liệu)
def get_locations(db: Session):
    return db.query(Location).options(joinedload(Location.prices)).all()

# HÀM TẠO ĐỊA ĐIỂM ĐÃ SỬA LẠI DÒNG RETURN:
def create_location(db: Session, location_in: LocationCreate):
    # 1. Tạo bản ghi Location mới
    db_location = Location(
        name=location_in.name,
        address=location_in.address,
        latitude=location_in.latitude,
        longitude=location_in.longitude
    )
    db.add(db_location)
    db.flush() # Flush để lấy được db_location.id vừa sinh tự động mà chưa commit hẳn

    # 2. Tạo các bản ghi giá món ăn đi kèm (nếu có)
    for price_in in location_in.prices:
        db_price = PriceReport(
            location_id=db_location.id,
            item_name=price_in.item_name,
            price=price_in.price
        )
        db.add(db_price)
    
    # 3. Lưu tất cả vào Database
    db.commit()
    
    # 4. THAY ĐỔI Ở ĐÂY: Truy vấn lại chính xác quán vừa lưu và ÉP nạp kèm bảng giá prices
    return (
        db.query(Location)
        .options(joinedload(Location.prices))
        .filter(Location.id == db_location.id)
        .first()
    )