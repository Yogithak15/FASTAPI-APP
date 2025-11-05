from pydantic import BaseModel

class UserCreate(BaseModel):
    name:str
    email:str

class StudentCreate(BaseModel):
    name: str
    roll_number: str
    email: str