from fastapi import FastAPI
from . import models, database, auth
from .routers import employees, auth as auth_router
from .crud import create_user
from .schemas import UserInDB
from sqlalchemy.orm import Session

# Create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Employee Management API")

app.include_router(auth_router.router)
app.include_router(employees.router)

@app.on_event("startup")
def startup_event():
    # Create an initial admin user for testing
    db = database.SessionLocal()
    try:
        user = db.query(models.User).filter(models.User.username == "admin").first()
        if not user:
            hashed_password = auth.get_password_hash("admin")
            create_user(db, UserInDB(username="admin", hashed_password=hashed_password))
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Employee Management API. Go to /docs for Swagger UI."}
