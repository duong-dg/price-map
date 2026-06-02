from typing import List

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from app import schemas
from app.api.endpoints import upload
from app.db.base import Base
from app.db.database import engine, get_db
from app.models.location import Location, PriceReport

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Price Map API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(upload.router, prefix="/api/v1", tags=["upload"])


@app.get("/api/v1/locations", response_model=List[schemas.LocationResponse])
def get_all_locations(db: Session = Depends(get_db)):
    return db.query(Location).all()


@app.post("/api/v1/locations", response_model=schemas.LocationResponse)
def create_location(location_data: schemas.LocationCreate, db: Session = Depends(get_db)):
    db_location = Location(
        name=location_data.name,
        address=location_data.address,
        latitude=location_data.latitude,
        longitude=location_data.longitude,
    )
    db.add(db_location)
    db.commit()
    db.refresh(db_location)

    for price_item in location_data.prices:
        db_price = PriceReport(**price_item.model_dump(), location_id=db_location.id)
        db.add(db_price)

    db.commit()
    db.refresh(db_location)
    return db_location
