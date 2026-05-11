from fastapi import APIRouter, HTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from starlette.requests import Request
import bcrypt
from db import users_db, UserRegister, UserLogin
from auth_utils import create_token



router = APIRouter()
limiter = Limiter(key_func=get_remote_address) 

@router.post("/register", status_code=201)

@limiter.limit("10/minute") #10 tries per minute

def register(request: Request, body: UserRegister):
    if body.email in users_db:
        raise HTTPException(400, "this email already registered!")
    

    hashed = bcrypt.hashpw(body.password.encode(), bcrypt.gensalt()).decode() #hash and decode, to store them hashed in db

    users_db[body.email] = {"email": body.email, "hashed_password": hashed, "role": "user"} #store the user in db, with role for future use (admin etc)
    return {"message": "User registered"}






@router.post("/login")
@limiter.limit("10/minute") #10 tries per minute
def login(request: Request, body: UserLogin):
    user = users_db.get(body.email) #check if email exists

    if not user or not bcrypt.checkpw(body.password.encode(), user["hashed_password"].encode()): #check for matching password
        raise HTTPException(401, "invalid credentials!")
    

    return {"token": create_token(body.email)}