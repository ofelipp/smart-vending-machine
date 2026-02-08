from fastapi import FastAPI
from typing import List

from domain.product import Product

app = FastAPI()

@app.get("/products")
async def list_products() -> List[Product]:
    products = [
        Product(id=1, name="Soda", price=1.5),
        Product(id=2, name="Chips", price=1.0),
        Product(id=3, name="Candy", price=0.75),
    ]
    return products

@app.get("/products/{product_id}/buy")
async def buy_product(product_id: int) -> str:
    return f"Product with id {product_id} has been purchased!"
