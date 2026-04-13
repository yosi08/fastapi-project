from fastapi import FastAPI, Depends, HTTPException, Query
from typing import Optional

app = FastAPI(title="보안 도서 관리 API", version="1.0.0")

def verify_access(token: str = Query(..., description="액세스 토큰")):
    if token != "library-access":
        raise HTTPException(status_code=401, detail="유효하지 않은 토큰입니다.")
    return token


def get_db_session():
    db = {
        "1": "FastAPI 기초",
        "2": "Python 심화",
        "3": "알고리즘과 자료구조",
        "4": "클린 코드",
    }
    try:
        yield db
    finally:
        pass

def search_filter(q: Optional[str] = Query(None, description="도서명 검색어")):
    return q


def check_librarian_role(role: str = Query(..., description="사용자 역할")):
    if role != "librarian":
        raise HTTPException(status_code=403, detail="도서 등록은 사서(librarian)만 가능합니다.")
    return role

@app.get("/books", summary="전체 도서 목록 조회")
def get_books(
    _token=Depends(verify_access),
    db=Depends(get_db_session),
    q=Depends(search_filter),
):

    if q:
        filtered = {k: v for k, v in db.items() if q.lower() in v.lower()}
        return {"검색어": q, "결과": filtered}
    return {"도서목록": db}


@app.post("/books", summary="신규 도서 등록 (사서 전용)")
def create_book(
    title: str = Query(..., description="등록할 도서명"),
    _token=Depends(verify_access),
    role=Depends(check_librarian_role),
):

    return {
        "message": "도서가 성공적으로 등록되었습니다.",
        "등록도서": title,
        "등록자권한": role,
    }


@app.get("/books/{book_id}", summary="특정 도서 상세 조회")
def get_book(
    book_id: str,
    _token=Depends(verify_access),
    db=Depends(get_db_session),
):

    if book_id not in db:
        raise HTTPException(status_code=404, detail=f"ID '{book_id}'에 해당하는 도서가 없습니다.")
    return {"도서ID": book_id, "도서명": db[book_id]}