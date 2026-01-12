from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Donor(Base):
    __tablename__ = "donors"

    donor_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    blood_type = Column(String(5))
    organs = Column(String(100))
    availability_status = Column(String(20))
    location = Column(String(100))
