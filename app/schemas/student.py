from pydantic import BaseModel, EmailStr


class StudentCreate(BaseModel):

    roll_number: str
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    department: str
    course: str



class StudentResponse(StudentCreate):

    id: int

    class Config:
        from_attributes = True