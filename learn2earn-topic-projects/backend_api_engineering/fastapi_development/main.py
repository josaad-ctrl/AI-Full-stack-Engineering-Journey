from fastapi import FastAPI
app=FastAPI(title="Learning Service")
@app.get("/health")
def health(): return {"status":"ok"}
@app.get("/api/v1/subjects")
def subjects(): return ["Chemistry","Mathematics"]
