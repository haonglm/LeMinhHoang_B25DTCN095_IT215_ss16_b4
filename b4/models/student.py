from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class StudentModel(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)

    courses = relationship(
        "CourseModel",
        secondary="enrollments",
        back_populates="students"
    )