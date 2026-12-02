from fastapi import FastAPI
from pydantic import BaseModel, Field
app=FastAPI(title="Public Student Models")
class StudentInput(BaseModel):
    name:str=Field(min_length=1)
    score:int=Field(ge=0,le=100)
class StudentPublic(StudentInput):
    passed:bool
@app.post("/students",response_model=StudentPublic)
def report(payload:StudentInput):
    return {**payload.model_dump(),"passed":payload.score>=75,"internal_note":"demo only"}
