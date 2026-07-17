from fastapi import APIRouter,Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.teachers import TeacherCreate

from app.services.teacher_service import (
    create_teacher,
    get_teachers
)

router=APIRouter(
    prefix="/teachers",
    tags=["Teachers"]
)



@router.post("/")
def add_teacher(
    teacher:TeacherCreate,
    db:Session=Depends(get_db)
):

    return create_teacher(
        db,
        teacher
    )



@router.get("/")
def all_teachers(
    db:Session=Depends(get_db)
):

    return get_teachers(db)