from pydantic import BaseModel, Field
class Student(BaseModel):
    student_id:str=Field(min_length=1)
    score:int=Field(ge=0,le=100)
if __name__=="__main__": print(Student(student_id="A01",score=82).model_dump())
