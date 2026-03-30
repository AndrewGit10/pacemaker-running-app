from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models import Workout

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{user_id}")
def get_workouts(user_id: int, db: Session = Depends(get_db)):
    workouts = db.query(Workout).filter(Workout.user_id == user_id).all()
    return workouts


@router.post("/")
def add_workout(data: dict, db: Session = Depends(get_db)):
    workout = Workout(
        user_id=data["user_id"],
        date=data["date"],
        distance=data["distance"],
        notes=data.get("notes", ""),
    )

    db.add(workout)
    db.commit()

    return {"message": "Workout added"}

@router.get("/{user_id}")
def get_workouts(user_id: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Workout).filter(Workout.user_id == user_id).all()