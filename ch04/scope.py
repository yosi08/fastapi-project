import os
from fastapi import FastAPI, APIRouter, HTTPException, Query, Depends
from starlette.status import HTTP_403_FORBIDDEN

# FastAPI app initialization
app = FastAPI()

# 1. 의존성으로 사용할 검증 함수
async def verify_router_token(router_token: str = Query(...)):
    # Token is fetched from environment variables
    expected_token = os.getenv("ROUTER_SECRET_TOKEN", "router-secret")

    if router_token != expected_token:
        raise HTTPException(
            status_code=HTTP_403_FORBIDDEN,
            detail="라우터 접근 권한이 없는 토큰입니다."
        )
    return router_token

# 2. APIRouter 설정
items_router = APIRouter(
    prefix="/items",
    tags=["items"],
    dependencies=[Depends(verify_router_token)]  # Global dependency
)

# 3. 라우터 하위 경로 함수들
@items_router.get("/")
async def read_items():
    return [{"item_id": "Portal Gun"}, {"item_id": "Plumbus"}]

@items_router.get("/{item_id}")
async def read_item(item_id: str):
    return {"item_id": item_id, "status": "verified"}

# 4. 메인 앱에 라우터 등록
app.include_router(items_router)