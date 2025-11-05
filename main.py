# main.py

from fastapi import FastAPI
from database import Base, engine
from controllers.user_controller import router as user_router
from models.models import User 
from controllers.student_controller import router as student_router
from models.models import Student

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_router)
app.include_router(student_router)

# if __name__ == "__main__":
#     uvicorn.run("main:app",host="127.0.0.1",port=8000,reload=True)
