from fastapi import FastAPI
from enum import Enum
app = FastAPI()
from pydantic import BaseModel


class product(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None





@app.post("/product/")
async def create_item(item: product):
    return item

class modelName(str, Enum):
    nom = "lontsie"
    prenom = "boris"
    famille = "yemagou"

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/item/{infos}")
async def read_item(infos:modelName):
    return {"vous etes ": infos}

@app.get("/files/{file_path:path}")
async def read_file(file_path: str):
    return {"file_path": file_path}

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10):
    return fake_items_db[skip : skip + limit]

@app.get("/users/{user_id}/items/{item_id}")
async def read_user_item(
    user_id: int, item_id: str, q: str | None = None, short: bool = False
):
    item = {"item_id": item_id, "owner_id": user_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update(
            {"description": "This is an amazing item that has a long description"}
        )
    return item