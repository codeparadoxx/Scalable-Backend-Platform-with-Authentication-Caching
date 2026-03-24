from fastapi import APIRouter, HTTPException, Depends
from models.user_model import UserCreate
from services.user_service import create_user, get_user_by_email, login_user
from utils.jwt_handler import create_access_token
from utils.dependencies import get_current_user
from utils.cache import redis_client
from fastapi import Depends, HTTPException

import json

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/signup")
def signup(user: UserCreate):
    existing = get_user_by_email(user.email)
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    user_id = create_user(user.dict())
    return {"message": "User created", "id": user_id}


@router.post("/login")
def login(user: dict):
    db_user = login_user(user["email"], user["password"])

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": db_user["email"]})
    return {"access_token": token}


@router.get("/profile")
def get_profile(user=Depends(get_current_user)):
    email = user["sub"]

    # 🔥 1. Check cache
    cached_user = redis_client.get(email)
    if cached_user:
        return {"source": "cache", "data": json.loads(cached_user)}

    # 🔥 2. Fetch from DB
    db_user = get_user_by_email(email)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    user_data = {"email": db_user["email"]}

    # 🔥 3. Store in cache (TTL = 60 sec)
    redis_client.setex(email, 60, json.dumps(user_data))

    return {"source": "db", "data": user_data}