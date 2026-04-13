import sqlite3

conn = sqlite3.connect('books.db')

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS person (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER
)
""")

conn.commit()

cur.execute("insert into person (name, age) values (?, ?)", ("choi", 25))new_person = {"name": "jung", "age":30}
cur.execute("insert into person (name, age) values (:name, :age)", new_person)

name = "kim"
age = 20
cur.execute("insert into person (name, age) values (:name, :age)", (name, age))

cur.execute("select * from person")
rows = cur.fetchall()
for row in rows:
    print(row)

cur.execute("select * from person where id = ?", (1,))
rows = cur.fetchone()
print(row)

cur.execute("select * from person")
rows = cur.fetchmany(3)

conn.commit()

query = "update person set age = :age where name = ;name"
params = {"name": "jung", "age":31}

cur.execute(query, params)

conn.commit()

cur.execute("delete from person where name = ?", ("bod",))

conn.close()
