from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base_class import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    locations = relationship("Location", back_populates="owner")

class Location(Base):
    __tablename__ = "locations"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    address = Column(String, nullable=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    owner = relationship("User", back_populates="locations")
    prices = relationship("PriceReport", back_populates="location", cascade="all, delete-orphan")

class PriceReport(Base):
    __tablename__ = "price_reports"
    id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("locations.id", ondelete="CASCADE"), nullable=False)
    item_name = Column(String, index=True, nullable=False)
    price = Column(Float, nullable=False)
    bill_image = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    location = relationship("Location", back_populates="prices")
    interactions = relationship("Interaction", back_populates="price_report", cascade="all, delete-orphan")

    @property
    def likes(self):
        return len([i for i in self.interactions if i.type == 'LIKE'])

    @property
    def dislikes(self):
        return len([i for i in self.interactions if i.type == 'DISLIKE'])

class Interaction(Base):
    __tablename__ = "interactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    price_report_id = Column(Integer, ForeignKey("price_reports.id"), nullable=False)
    type = Column(String, nullable=False)
    price_report = relationship("PriceReport", back_populates="interactions")