import sys 
sys.path.append("..")

from fastapi import APIRouter, HTTPException, Depends
from db import orders_db, products_db, next_ids, OrderCreate
from auth_utils import get_current_user, require_admin

router = APIRouter(dependencies=[Depends(get_current_user)])

@router.get("/")
def list_orders(user: str = Depends(require_admin)):
    return [o for o in orders_db.values() if o["user_email"] == user] 



@router.get("/{order_id}")
def get_order(order_id: int, user: str = Depends(get_current_user)):
    order = orders_db.get(order_id)

    if not order or order["user_email"] != user:
        raise HTTPException(404, "Order not found!")
    return order



@router.post("/", status_code=201)
def create_order(body: OrderCreate, user: str = Depends(get_current_user)):
    product = products_db.get(body.product_id)
    if not product:
        raise HTTPException(404, "Product not found!")
    
    if product["stock"] < body.quantity:
        raise HTTPException(422, "Insufficient stock!") #business logic error, so 422
    
    oid = next_ids["order"]

    orders_db[oid] = {"id": oid, "user_email": user, **body.model_dump()}


    product["stock"] -= body.quantity #minus from overall stock
    next_ids["order"] += 1
    return orders_db[oid]



@router.delete("/{order_id}", status_code=204)
def delete_order(order_id: int, user: str = Depends(get_current_user)):
    order = orders_db.get(order_id)

    if not order or order["user_email"] != user:
        raise HTTPException(404, "Order not found!")
    del orders_db[order_id]
    return {"message": "Order deleted!"}