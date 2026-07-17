from sqlalchemy.orm import Session

def create_teacher(db: Session, teacher):
    return {
        "message": "Teacher created successfully"
    }

def get_teachers(db: Session):
    return []