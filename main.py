from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio

app = FastAPI()

# ✅ In-memory dictionary store
store = {}

# ✅ Request Model
class Item(BaseModel):
    name: str
    price: int
    quantity: int
    category: str
    discount: int
    gst: int


# ✅ CREATE (POST)
@app.post("/items/")
async def create_item(item: Item):
    await asyncio.sleep(0.1)

    if item.name in store:
        raise HTTPException(status_code=400, detail="Item already exists")

    store[item.name] = item.dict()
    return {"message": "Item created successfully"}


# ✅ GET SINGLE ITEM
@app.get("/items/{name}")
async def get_item(name: str):
    await asyncio.sleep(0.1)

    if name not in store:
        raise HTTPException(status_code=404, detail="Item not found")

    return store[name]


# ✅ UPDATE (PUT)
@app.put("/items/{name}")
async def update_item(name: str, updated_item: Item):
    await asyncio.sleep(0.1)

    if name not in store:
        raise HTTPException(status_code=404, detail="Item not found")

    store[name] = updated_item.dict()
    return {"message": "Item updated successfully"}


# ✅ DELETE
@app.delete("/items/{name}")
async def delete_item(name: str):
    await asyncio.sleep(0.1)

    if name not in store:
        raise HTTPException(status_code=404, detail="Item not found")

    del store[name]
    return {"message": "Item deleted successfully"}