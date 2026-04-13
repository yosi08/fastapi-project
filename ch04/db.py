app = FastAPI()


class Database:

    def __init__(self):
        self.connection = "데이터베이스 연결"

    def get_connect(self):
        return self.connection


def get_db():
    db = Database()

    return db.get_connect()


@app.get("/db")
async def read_db(connection: str = Depends(get_db)):
    return {"db_connect": connection}