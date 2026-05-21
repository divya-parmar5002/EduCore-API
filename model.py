from pydantic import BaseModel
from typing import List

class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str
    email: str
    marks: int

students: List[Student]=[]

