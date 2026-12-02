from fastapi import FastAPI, HTTPException, Query
app=FastAPI(title="Resource Search")
records=[{"id":1,"subject":"Chemistry"},{"id":2,"subject":"Mathematics"}]
@app.get("/resources")
def list_resources(subject: str | None=None, limit:int=Query(10,ge=1,le=100)):
    return [r for r in records if subject is None or r["subject"].casefold()==subject.casefold()][:limit]
@app.get("/resources/{resource_id}")
def get_resource(resource_id:int):
    for r in records:
        if r["id"]==resource_id: return r
    raise HTTPException(404,"Resource not found")
