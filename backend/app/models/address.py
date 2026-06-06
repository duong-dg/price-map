from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Province(Base):
    __tablename__ = "provinces"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    image_url = Column(String, nullable=True)

    districts = relationship("District", back_populates="province")
    locations = relationship("Location", back_populates="province")

class District(Base):
    __tablename__ = "districts"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    province_id = Column(String, ForeignKey("provinces.id"))

    province = relationship("Province", back_populates="districts")
    wards = relationship("Ward", back_populates="district")
    locations = relationship("Location", back_populates="district")

class Ward(Base):
    __tablename__ = "wards"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    district_id = Column(String, ForeignKey("districts.id"))

    district = relationship("District", back_populates="wards")
    locations = relationship("Location", back_populates="ward")