import secrets
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from jose import jwt
from passlib.context import CryptContext
from pydantic import BaseModel
from sqlmodel import Session, select

from app.database import get_session
from app.models import User

router = APIRouter(prefix="/users", tags=["users"])
auth_router = APIRouter(prefix="/auth", tags=["auth"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = "pol-eat-heck-dev-secret"
ALGORITHM = "HS256"


class UserCreateRequest(BaseModel):
    username: str
    password: Optional[str] = None


class LoginRequest(BaseModel):
    username: str
    password: str


@router.post("/", status_code=201, summary="Créer un compte utilisateur")
def create_user(data: UserCreateRequest, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.username == data.username)).first()
    if existing:
        raise HTTPException(status_code=409, detail="Nom d'utilisateur déjà utilisé")

    raw_password = data.password or secrets.token_urlsafe(8)
    user = User(username=data.username, password=pwd_context.hash(raw_password))
    session.add(user)
    session.commit()
    session.refresh(user)
    return {
        "id": user.id,
        "username": user.username,
        "generated_password": None if data.password else raw_password,
    }


@auth_router.post("/login", summary="Connexion utilisateur")
def login(data: LoginRequest, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.username == data.username)).first()
    if not user or not pwd_context.verify(data.password, user.password):
        raise HTTPException(status_code=401, detail="Identifiants invalides")

    token = jwt.encode({"sub": str(user.id), "username": user.username}, SECRET_KEY, algorithm=ALGORITHM)
    return {
        "access_token": token,
        "token_type": "bearer",
        "user_id": user.id,
        "username": user.username,
    }


@router.patch("/{uid}", summary="Update specific information for current user")
def modify(uid: int, session: Session = Depends(get_session)):
    # Version mock : on remplira avec la vraie logique plus tard
    return {"uid": uid, "message": "not implemented"}