from sqlalchemy import Column,Integer,String

from app.core.database import Base


class Teacher(Base):

    __tablename__="teachers"


    id=Column(
        Integer,
        primary_key=True
    )

    name=Column(
        String(100),
        nullable=False
    )

    email=Column(
        String(100),
        unique=True
    )

    phone=Column(
        String(15)
    )

    subject=Column(
        String(100)
    )