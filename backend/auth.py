from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models import User
from passlib.context import CryptContext
from jose import jwt

from fastapi import Depends
from fastapi.security import HTTPBearer
from jose import jwt

security = HTTPBearer()

def get_current_user(token=Depends(security)):
    payload = jwt.decode(token.credentials, SECRET, algorithms=[ALGORITHMS])
    return payload["sub"]

router = APIRouter()

SECRET = "supersecretkey"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(password: str, hashed: str):
    return pwd_context.verify(password, hashed)


def create_token(user_id: int):
    return jwt.encode({"sub": str(user_id)}, SECRET, algorithm=ALGORITHM)


@router.post("/register")
def register(data: dict, db: Session = Depends(get_db)):
    user = User(
        email=data["email"],
        password=hash_password(data["password"]),
        role=data.get("role", "athlete"),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {"message": "User created"}


@router.post("/login")
def login(data: dict, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data["email"]).first()

    if not user or not verify_password(data["password"], user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token(user.id)

    return {"token": token, "role": user.role}