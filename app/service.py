DISCOUNT_RATE = 0.1

def calculate_discount_price(original_price: int) -> int:
    return int(original_price * (1 - DISCOUNT_RATE))

def create_book_service(db, book):
    discount_price = calculate_discount_price(book.original_price)

    cur = db.cursor()
    cur.execute(
        """
        INSERT INTO books (title, original_price, discount_price, stock)
        VALUES (?, ?, ?, ?)
        """,
        (book.title, book.original_price, discount_price, book.stock)
    )
    db.commit()

    return cur.lastrowid, discount_price

def get_books_service(db):
    cur = db.cursor()
    cur.execute("SELECT id, title, discount_price FROM books")
    return cur.fetchall()

def get_book_service(db, book_id: int):
    cur = db.cursor()
    cur.execute(
        "SELECT id, title, discount_price FROM books WHERE id = ?",
        (book_id,)
    )
    return cur.fetchone()

def update_book_service(db, book_id: int, book):
    fields = []
    values = []

    if book.title is not None:
        fields.append("title = ?")
        values.append(book.title)
    if book.original_price is not None:
        fields.append("original_price = ?")
        values.append(book.original_price)
        fields.append("discount_price = ?")
        values.append(calculate_discount_price(book.original_price))
    if book.stock is not None:
        fields.append("stock = ?")
        values.append(book.stock)

    if not fields:
        return False

    values.append(book_id)
    cur = db.cursor()
    cur.execute(
        f"UPDATE books SET {', '.join(fields)} WHERE id = ?",
        values
    )
    db.commit()
    return True

def delete_book_service(db, book_id: int):
    cur = db.cursor()
    cur.execute("DELETE FROM books WHERE id = ?", (book_id,))
    db.commit()