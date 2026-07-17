from sqlalchemy.orm import Session

from app.models.teacher import Teacher



def create_teacher(
    db:Session,
    teacher
):

    new_teacher=Teacher(

        name=teacher.name,

        email=teacher.email,

        phone=teacher.phone,

        subject=teacher.subject

    )


    db.add(new_teacher)

    db.commit()

    db.refresh(new_teacher)


    return new_teacher



def get_teachers(db):

    return db.query(Teacher).all()