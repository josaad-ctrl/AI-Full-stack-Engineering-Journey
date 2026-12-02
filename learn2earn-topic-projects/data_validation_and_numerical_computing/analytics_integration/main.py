from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
app=FastAPI(title="Analytics Integration")
class Summary(BaseModel):
    student_count:int
    mean_score:float
    pass_count:int
@app.get("/summary",response_model=Summary)
def summary():
    a=np.array([70,80,90]); return {"student_count":int(a.size),"mean_score":float(a.mean()),"pass_count":int((a>=75).sum())}
