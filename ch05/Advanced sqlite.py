import sqlite3

conn = sqlite3.connect("advanced_example.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL
    )
""")
conn.commit()


def add_user():
    name = input("추가할 이름을 입력하세요: ")
    age = input("나이를 입력하세요: ")

    try:
        age = int(age)
    except ValueError:
        print("나이는 숫자로 입력해야 합니다.")
        return

    cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (name, age))
    conn.commit()
    print(f"'{name}'(나이 {age})이(가) 추가되었습니다.")


def delete_user_by_id():
    user_id = input("삭제할 사용자의 ID를 입력하세요: ")

    try:
        user_id = int(user_id)
    except ValueError:
        print("ID는 숫자로 입력해야 합니다.")
        return

    # 존재 여부 먼저 확인
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    if user is None:
        print(f"ID {user_id}에 해당하는 사용자가 없습니다.")
    else:
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
        print(f"ID {user_id} ({user[1]})이(가) 삭제되었습니다.")


def increase_age_by_id():
    user_id = input("나이를 +1할 사용자의 ID를 입력하세요: ")

    try:
        user_id = int(user_id)
    except ValueError:
        print("ID는 숫자로 입력해야 합니다.")
        return

    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    if user is None:
        print(f"ID {user_id}에 해당하는 사용자가 없습니다.")
    else:
        cursor.execute("UPDATE users SET age = age + 1 WHERE id = ?", (user_id,))
        conn.commit()
        print(f"{user[1]}의 나이: {user[2]} → {user[2] + 1}")


def show_all_users():
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    if not rows:
        print("등록된 사용자가 없습니다.")
        return

    print("\n전체 사용자 목록")
    print("-" * 30)
    for row in rows:
        print(f"  ID: {row[0]} | 이름: {row[1]} | 나이: {row[2]}")
    print("-" * 30)


# ── 메인 메뉴 ──
def main():
    while True:
        print("\n===== 사용자 관리 프로그램 =====")
        print("1. 사용자 추가")
        print("2. 전체 조회")
        print("3. ID로 삭제")
        print("4. 나이 +1 업데이트")
        print("5. 종료")

        choice = input("메뉴를 선택하세요 (1~5): ")

        if choice == "1":
            add_user()
        elif choice == "2":
            show_all_users()
        elif choice == "3":
            delete_user_by_id()
        elif choice == "4":
            increase_age_by_id()
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break
        else:
            print("1~5 중에서 선택해주세요.")

    conn.close()


if __name__ == "__main__":
    main()