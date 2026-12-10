from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class item(BaseModel):
    name:str
    price:float
    is_offer: bool | None= None



@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_items(item_id: int, q: str | None= None):
    return{"items_id": item_id, "q": q}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: item):
    return{"item_name": item.name, "item_id": item_id}