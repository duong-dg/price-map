from sqlalchemy.orm import Session, joinedload
from app.models import Location, PriceReport, Province, District, Ward
from app.schemas.location import LocationCreate

def get_locations(db: Session):
    return db.query(Location).options(joinedload(Location.prices)).all()

def create_location(db: Session, location_in: LocationCreate, user_id: int): # <-- Nhận user_id từ router chuyển xuống
    # 1. Tự động bốc tên hành chính gộp full_address
    province = db.query(Province).filter(Province.id == location_in.province_id).first()
    district = db.query(District).filter(District.id == location_in.district_id).first()
    ward = db.query(Ward).filter(Ward.id == location_in.ward_id).first()
    
    address_parts = [location_in.street_address]
    if ward: address_parts.append(ward.name)
    if district: address_parts.append(district.name)
    if province: address_parts.append(province.name)
    full_address = ", ".join(address_parts)

    # 2. Tạo bản ghi Location kèm user_id chuẩn
    db_location = Location(
        name=location_in.name,
        latitude=location_in.latitude,
        longitude=location_in.longitude,
        street_address=location_in.street_address,
        province_id=location_in.province_id,
        district_id=location_in.district_id,
        ward_id=location_in.ward_id,
        full_address=full_address,
        user_id=user_id  # <--- Hết lỗi NULL ở đây!
    )
    db.add(db_location)
    db.flush()

    # 3. Lưu mảng giá món ăn lồng bên trong
    for price_in in location_in.prices:
        db_price = PriceReport(
            location_id=db_location.id,
            item_name=price_in.item_name,
            price=price_in.price,
            bill_image=price_in.bill_image
        )
        db.add(db_price)
    
    db.commit()
    
    return (
        db.query(Location)
        .options(joinedload(Location.prices))
        .filter(Location.id == db_location.id)
        .first()
    )