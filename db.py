import bcrypt
from pydantic import BaseModel
from typing import Optional

users_db: dict = {}
products_db: dict = {}
orders_db: dict = {}
next_ids = {"product": 1, "order": 1}


users_db["admin@mail.com"] = {
    "email": "admin@mail.com",
    "hashed_password": bcrypt.hashpw(b"admin", bcrypt.gensalt()).decode(), 
    "role": "admin"
}

class UserRegister(BaseModel):
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str





class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int




class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None

class OrderCreate(BaseModel):
    product_id: int
    quantity: int


print(users_db)