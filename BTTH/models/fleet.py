from BTTH.database import Base 
from sqlalchemy import Column , String , Integer , ForeignKey
from sqlalchemy.orm import relationship

class FleetModel(Base):
    __tablename__ = "fleet"

    id = Column(Integer , primary_key= True )
    name = Column(String(50) , nullable=False)

    drivers = relationship("FleetModel" , back_populates= "fleet") 