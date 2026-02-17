from pydantic import BaseModel,EmailStr
from typing import Optional

class Student(BaseModel):
    name: str
    email: Optional[EmailStr]=None
    age: int
    grade: str
    
class Feedback(BaseModel):
    text: str
    