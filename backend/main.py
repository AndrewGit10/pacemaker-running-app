from fastapi import FastAPI
from backend.auth import router as auth_router
from backend.workouts import router as workouts_router
from backend.strava import router as strava_router

from backend.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(workouts_router, prefix="/workouts", tags=["workouts"])
app.include_router(strava_router, prefix="/strava", tags=["strava"])

@app.get("/")
def root():
    return {"message": "Running Coach API is live"}