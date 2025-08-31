from fastapi import FastAPI
from db import test_db_connection
from routes import teacher_routes

app = FastAPI()

@app.on_event("startup")
async def startup():
    print("Welcome to fast_api")
    test_db_connection()
    
app.include_router(teacher_routes.router, prefix='/auth',tags=["teacher"])

