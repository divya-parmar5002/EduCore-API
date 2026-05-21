from fastapi import FastAPI
from routes.student import router
app=FastAPI(
    title="Edu_Core_API",
    description="CRUD API using FASTAPI",
    version="1.0.0"
)
app.include_router(router)