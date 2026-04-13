from pydantic import BaseModel, Field
from datetime import datetime

class LostItem(BaseModel):
    id: int
    item_name: str = Field(min_length=2, max_length=20)
    found_place: str = Field(min_length=2, max_length=30)
    found_time: datetime
    is_returned: bool = False

if __name__ == "__main__":
    test = LostItem(
        id=99,
        item_name="테스트 지갑",
        found_place="정문",
        found_time="2025-01-01T09:00:00",
        is_returned=False
    )
    print("found_time type:", type(test.found_time))
    print("found_time value:", test.found_time)