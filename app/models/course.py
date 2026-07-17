from sqlalchemy import Column,Integer,String

from app.core.database import Base


class Course(Base):

    __tablename__="courses"


    id=Column(
        Integer,
        primary_key=True
    )


    name=Column(
        String(100)
    )


    duration=Column(
        String(50)
    )