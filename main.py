from fastapi import FastAPI
from routers import auth, products, orders
from logger import LoggerMiddleware

app = FastAPI()




app.add_middleware(LoggerMiddleware)
app.include_router(auth.router, prefix="/auth")
app.include_router(products.router, prefix="/products")
app.include_router(orders.router, prefix="/orders")