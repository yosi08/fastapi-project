from typing import Optional
from fastapi import FastAPI, Header, Query

app = FastAPI()

todos = [
    {"id": 1, "title": "study_fastapi", "done": False},
    {"id": 2, "title": "do_homework", "done": True},
    {"id": 3, "title": "clean_room", "done": False},
]

@app.get("/todos")
def get_all_todos():
    return {"todos" :todos}

@app.get("/todos/search/{title}")
def get_todo_by_title(title: str):
    for todo in todos:
        if todo["title"] == title:
            return {"id": todo["id"], "title": todo["title"]}
    return {"error": "Todo not found"}


@app.get("/todos/filter")
def filter_todos_by_done(done: Optional[bool] = Query(None)):
    if done is None:
        return {"todos": todos}

    filtered_todos = [todo for todo in todos if todo["done"] == done]
    return {"todos": filtered_todos}

@app.get("/todos/user")
def get_todos_with_user(user_name: Optional[str] = Header(None, alias="X-User-Name")):
    return {
        "user": user_name if user_name else "Anonymous",
        "todos": todos
    }