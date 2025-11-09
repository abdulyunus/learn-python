# Write a function to create an inventory management FastAPI app with endpoints to add, view, and delete items.
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List

# Create FastAPI app
app = FastAPI(
    title="Inventory Management API",
    description="A simple API to manage inventory items.",
    version="1.0.0",
)
# In-memory inventory storage
inventory = {}
# Pydantic model for inventory item
class Item(BaseModel):
    id: int
    name: str
    quantity: int
# ------------------------------
# POST /items
# ------------------------------
@app.post("/items", summary="Add a new item to the inventory")
def add_item(item: Item):
    """Add a new item to the inventory."""
    if item.id in inventory:
        raise HTTPException(status_code=400, detail="Item with this ID already exists.")
    inventory[item.id] = item
    return JSONResponse(content={"message": "Item added successfully."}, status_code=201)
# ------------------------------
# GET /items
# ------------------------------
@app.get("/items", summary="View all items in the inventory", response_model=List[Item])
def view_items():
    """View all items in the inventory."""
    return list(inventory.values())
# ------------------------------
# DELETE /items/{item_id}
# ------------------------------
@app.delete("/items/{item_id}", summary="Delete an item from the inventory")
def delete_item(item_id: int):
    """Delete an item from the inventory."""
    if item_id not in inventory:
        raise HTTPException(status_code=404, detail="Item not found.")
    del inventory[item_id]
    return JSONResponse(content={"message": "Item deleted successfully."}, status_code=200)

# ------------------------------
# To run the app, use the command:
# uvicorn Inventory_app:app --reload
# ------------------------------

