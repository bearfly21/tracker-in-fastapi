from fastapi import FastAPI
import uvicorn
from database import Base, engine
from accounts.views import auth_route
from app.views import app_route

app = FastAPI()

app.include_router(auth_route, tags=["auth"])
app.include_router(app_route, tags=["app"])

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)
