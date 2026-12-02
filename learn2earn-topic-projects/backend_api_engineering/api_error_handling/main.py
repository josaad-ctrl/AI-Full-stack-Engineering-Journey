from fastapi import FastAPI, HTTPException
app=FastAPI(title="Error Handling Lab")
@app.get("/resources/{resource_id}")
def get_resource(resource_id:int):
    if resource_id!=1: raise HTTPException(404,"Resource not found")
    return {"id":1}
@app.post("/resources/{resource_id}",status_code=201)
def create_resource(resource_id:int):
    if resource_id==1: raise HTTPException(409,"Resource already exists")
    return {"id":resource_id}
