from fastapi import FastAPI
from routers import employee_router
from database import Base, engine

app = FastAPI()

# Create DB tables
Base.metadata.create_all(bind=engine)

# Include employee routes
app.include_router(employee_router, prefix="/employees", tags=["Employees"])

# Root endpoint (this will respond to http://127.0.0.1:8000/)
@app.get("/")
def read_root():
    return {"message": "Welcome to the Employee Management API!"}


    