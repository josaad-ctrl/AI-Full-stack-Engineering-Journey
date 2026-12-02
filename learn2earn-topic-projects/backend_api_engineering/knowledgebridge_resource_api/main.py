from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
app=FastAPI(title="KnowledgeBridge Learning Resource API")
resources={1:{"id":1,"title":"Introductory Chemistry","subject":"Chemistry"},2:{"id":2,"title":"Algebra Basics","subject":"Mathematics"}}
class ResourceInput(BaseModel):
    title:str=Field(min_length=1)
    subject:str=Field(min_length=1)
class Resource(ResourceInput):
    id:int
@app.get("/health")
def health(): return {"status":"ok"}
@app.get("/api/v1/resources",response_model=list[Resource])
def list_resources(subject:str|None=None,limit:int=Query(100,ge=1,le=100)):
    return [r for r in resources.values() if not subject or r["subject"].casefold()==subject.casefold()][:limit]
# Recovered resource-counting logic from the submitted assessment.
@app.get("/api/v1/resources/count")
def count_resources(subject: str | None = None):
    if not subject:
        return {"count": len(resources)}
    target = subject.casefold()
    total = sum(1 for resource in resources.values() if (val := resource.get("subject")) and val.casefold() == target)
    return {"count": total}
@app.get("/api/v1/resources/{resource_id}",response_model=Resource)
def get_resource(resource_id:int):
    if resource_id not in resources: raise HTTPException(404,"Resource not found")
    return resources[resource_id]
@app.post("/api/v1/resources",status_code=201,response_model=Resource)
def create_resource(payload:ResourceInput):
    resource_id=max(resources,default=0)+1
    resources[resource_id]={"id":resource_id,**payload.model_dump()}
    return resources[resource_id]
