from fastapi import FastAPI
from fastapi.routing import APIRoute, APIRouter
from . import resource_api, assessment_api
app=FastAPI(title="KnowledgeBridge AI",description="Learn2Earn-inspired independent engineering portfolio. Current version implements backend and analytics; no AI model is implemented.")
for service in (resource_api.app, assessment_api.app):
    router=APIRouter(routes=[r for r in service.routes if isinstance(r,APIRoute)])
    app.include_router(router)

from .student_data import records,report
@app.get("/api/v1/analytics/student-records")
def student_records(): return report(records())
