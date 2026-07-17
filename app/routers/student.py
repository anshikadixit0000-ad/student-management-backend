from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.student import StudentCreate, StudentResponse

from app.services.student_service import (
    create_student,
    get_students,
    update_student,
    delete_student,
    search_student
)
from app.core.auth import get_current_user

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# Create Student
@router.post("/", response_model=StudentResponse)
def add_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return create_student(
        db,
        student
    )


# Get All Students
@router.get("/", response_model=list[StudentResponse])
def all_students(
    db: Session = Depends(get_db)
):
    return get_students(db)


# Update Student
@router.put("/{student_id}", response_model=StudentResponse)
def update_student_data(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    updated_student = update_student(
        db,
        student_id,
        student
    )

    if updated_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return updated_student


# Delete Student
@router.delete("/{student_id}")
def remove_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    deleted_student = delete_student(
        db,
        student_id
    )

    if deleted_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }


# Search Student
@router.get("/search/{name}")
def search(
    name: str,
    db: Session = Depends(get_db)
):
    return search_student(
        db,
        name
    )


# Test Route
@router.get("/test")
def test_router():
    return {
        "message": "Student router working"
    }

@router.get("/")
def all_students(
    db:Session=Depends(get_db),
    user=Depends(get_current_user)
):

    return get_students(db)
