from fastapi import FastAPI
from model import LostItem
from data import get_items, get_item_by_id, filter_items

app = FastAPI()

@app.get("/lost-items")
def get_lost_items(
    returned: bool | None = None,
    place: str | None = None
) -> list[LostItem]:
    return filter_items(returned=returned, place=place)

@app.get("/lost-items/{item_id}")
def get_lost_item(item_id: int) -> LostItem | dict:
    item = get_item_by_id(item_id)
    if item is None:
        return {"error": "not found"}
    return item