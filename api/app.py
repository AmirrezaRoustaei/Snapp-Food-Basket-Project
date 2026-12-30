
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Sample Basket API")

items = {}
active_coupon = None


class ItemRequest(BaseModel):
    item_id: str
    name: str
    price: float
    quantity: int = 1


class QuantityRequest(BaseModel):
    quantity: int


class CouponRequest(BaseModel):
    code: str


def basket_total():
    return sum(
        item["price"] * item["quantity"]
        for item in items.values()
    )


def basket_response():
    total = basket_total()
    discount = total * 0.10 if active_coupon == "SAVE10" else 0

    return {
        "items": list(items.values()),
        "total": round(total, 2),
        "discount": round(discount, 2),
        "final_total": round(total - discount, 2),
    }


@app.get("/basket")
def get_basket():
    return basket_response()


@app.post("/basket/items", status_code=201)
def add_item(request: ItemRequest):
    if not request.item_id.strip() or not request.name.strip():
        raise HTTPException(400, "Item ID and name are required")

    if request.price <= 0:
        raise HTTPException(400, "Price must be greater than zero")

    if not 1 <= request.quantity <= 5:
        raise HTTPException(400, "Quantity must be between 1 and 5")

    if request.item_id in items:
        raise HTTPException(409, "Item already exists")

    items[request.item_id] = {
        "item_id": request.item_id,
        "name": request.name,
        "price": request.price,
        "quantity": request.quantity,
    }

    return basket_response()


@app.patch("/basket/items/{item_id}")
def update_quantity(item_id: str, request: QuantityRequest):
    if item_id not in items:
        raise HTTPException(404, "Item not found")

    if not 1 <= request.quantity <= 5:
        raise HTTPException(400, "Quantity must be between 1 and 5")

    items[item_id]["quantity"] = request.quantity
    return basket_response()


@app.delete("/basket/items/{item_id}")
def delete_item(item_id: str):
    if item_id not in items:
        raise HTTPException(404, "Item not found")

    del items[item_id]
    return basket_response()


@app.post("/basket/coupon")
def apply_coupon(request: CouponRequest):
    global active_coupon

    if request.code != "SAVE10":
        raise HTTPException(400, "Invalid coupon")

    active_coupon = request.code
    return basket_response()
