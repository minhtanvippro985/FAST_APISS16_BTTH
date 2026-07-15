from BTTH.database import Base 
from sqlalchemy import Column , String , Integer , ForeignKey
from sqlalchemy.orm import relationship


class CarModel(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True)
    license_plate = Column(String(20) , nullable=False)
    status = Column(String(40) , default= "AVAILABLE" , nullable=False)
    
    drivers = relationship(
        "DriverModel",
        secondary= 'bookings',
        back_populates="cars"
    )