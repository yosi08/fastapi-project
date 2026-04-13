from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    original_price: int
    stock: int

class BookUpdate(BaseModel):
    title: str | None = None
    original_price: int | None = None
    stock: int | None = None

class BookResponse(BaseModel):
    id: int
    title: str
    discount_price: int