from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)

    roll_number = Column(
        String(50),
        unique=True,
        nullable=False
    )

    first_name = Column(
        String(50),
        nullable=False
    )

    last_name = Column(
        String(50),
        nullable=False
    )

    email = Column(
        String(100),
        unique=True,
        nullable=False
    )

    phone = Column(
        String(15)
    )

    department = Column(
        String(100)
    )

    course = Column(
        String(100)
    )