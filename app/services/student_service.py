from sqlalchemy.orm import Session

from app.models.student import Student
from app.schemas.student import StudentCreate



def create_student(
        db: Session,
        student: StudentCreate
):

    new_student = Student(

        roll_number=student.roll_number,

        first_name=student.first_name,

        last_name=student.last_name,

        email=student.email,

        phone=student.phone,

        department=student.department,

        course=student.course
    )


    db.add(new_student)

    db.commit()

    db.refresh(new_student)


    return new_student



def get_students(db: Session):

    return db.query(Student).all()


def update_student(
    db: Session,
    student_id: int,
    student_data: StudentCreate
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()


    if not student:
        return None


    student.roll_number = student_data.roll_number
    student.first_name = student_data.first_name
    student.last_name = student_data.last_name
    student.email = student_data.email
    student.phone = student_data.phone
    student.department = student_data.department
    student.course = student_data.course


    db.commit()
    db.refresh(student)

    return student



def delete_student(
    db: Session,
    student_id: int
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()


    if not student:
        return None


    db.delete(student)
    db.commit()

    return student



def search_student(
    db: Session,
    name: str
):

    return db.query(Student).filter(
        Student.first_name.contains(name)
    ).all()