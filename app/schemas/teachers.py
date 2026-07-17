from pydantic import BaseModel,EmailStr


class TeacherCreate(BaseModel):

    name:str
    email:EmailStr
    phone:str
    subject:str



class TeacherResponse(TeacherCreate):

    id:int


    class Config:

        from_attributes=True