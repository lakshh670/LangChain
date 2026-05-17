from pydantic import BaseModel,Field,EmailStr
from typing import Optional

# Pydantic gives the feature of cross validation

class Student(BaseModel):
    name:str='Lakshya'
    age:Optional[int]=None
    email:EmailStr
    cgpa:float=Field(gt=0,lt=10,default=5,description="A decimal value representing the cgpa of the student")
data={
    'name':"Lakshya",
    'age':20,
    'email':'abc@gmail.com',
    'cgpa':8.34
}
student=Student(**data) # ** unpacks the dictionary
print(student)
student_dict=dict(student)
print(student_dict)
