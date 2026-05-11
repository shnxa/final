from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from db import users_db

SECRET = "supersecretkey"
ALGORITHM = "HS256"
bearer = HTTPBearer()

def create_token(email: str) -> str:
    return jwt.encode({"sub": email}, SECRET, algorithm=ALGORITHM)

def get_current_user(creds: HTTPAuthorizationCredentials = Depends(bearer)) -> str:
    try:
        payload = jwt.decode(creds.credentials, SECRET, algorithms=[ALGORITHM]) 
        return payload["sub"] #check the token - email
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token!")
    
def require_admin(user: str = Depends(get_current_user)):
    if users_db[user]["role"] != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin access only!")
    return user