from sqlalchemy import Column, Integer, String
from database import Base

class StudentModel(Base):
    __tablename__ = "student_details"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    password = Column(String(255), nullable=False)
    phone_number = Column(String(20), nullable=False, unique=True)