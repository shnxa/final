from fastapi import APIRouter, HTTPException, Depends
from db import products_db, next_ids, ProductCreate, ProductUpdate
from auth_utils import get_current_user, require_admin

router = APIRouter()

@router.get("/")
def list_products():
    return list(products_db.values())



@router.get("/{product_id}")
def get_product(product_id: int):
    product = products_db.get(product_id)
    if not product:
        raise HTTPException(404, "Product not found!")
    return product



@router.post("/", status_code=201, dependencies=[Depends(require_admin)])
def create_product(body: ProductCreate):
    pid = next_ids["product"] 
    products_db[pid] = {"id": pid, **body.model_dump()} #unpack the body and add to dict
    next_ids["product"] += 1 #for unique ids
    print(products_db) 
    return products_db[pid]



@router.put("/{product_id}", dependencies=[Depends(require_admin)])
def update_product(product_id: int, body: ProductUpdate):
    product = products_db.get(product_id)

    if not product:
        raise HTTPException(404, "Product not found!")
    
    product.update({k: v for k, v in body.model_dump().items() if v is not None}) #update selectively, not all fields


    return product



@router.delete("/{product_id}", status_code=204, dependencies=[Depends(require_admin)])
def delete_product(product_id: int):
    if product_id not in products_db:
        raise HTTPException(404, "Product not found!")
    del products_db[product_id]
    raise HTTPException(204, "Product deleted!")