from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import JSONResponse, RedirectResponse, Response
from database import get_db, init_db
from models import BookCreate, BookUpdate, BookResponse
import service

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()

@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate, db=Depends(get_db)):
    book_id, discount_price = service.create_book_service(db, book)

    return BookResponse(
        id=book_id,
        title=book.title,
        discount_price=discount_price
    )

@app.get("/books")
def get_books(db=Depends(get_db)):
    books = service.get_books_service(db)
    return JSONResponse(content=[dict(row) for row in books])

@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db=Depends(get_db)):
    book = service.get_book_service(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return BookResponse(**dict(book))

@app.put("/books/{book_id}")
def update_book(book_id: int, book: BookUpdate, db=Depends(get_db)):
    success = service.update_book_service(db, book_id, book)
    if not success:
        raise HTTPException(status_code=400, detail="No fields to update")
    return Response(status_code=204)

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db=Depends(get_db)):
    service.delete_book_service(db, book_id)
    return RedirectResponse(
        url="/books",
        status_code=303
    )