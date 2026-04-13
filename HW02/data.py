from model import LostItem
from datetime import datetime

_items: list[LostItem] = [
    LostItem(
        id=1,
        item_name="검정 지갑",
        found_place="도서관 1층 열람실",
        found_time="2025-03-01T10:30:00",
        is_returned=False
    ),
    LostItem(
        id=2,
        item_name="에어팟 케이스",
        found_place="기숙사 3층 복도",
        found_time="2025-03-05T14:00:00",
        is_returned=True
    ),
    LostItem(
        id=3,
        item_name="학생증",
        found_place="도서관 2층 스터디룸",
        found_time="2025-03-10T09:15:00",
        is_returned=True
    ),
    LostItem(
        id=4,
        item_name="우산",
        found_place="기숙사 현관",
        found_time="2025-03-12T18:45:00",
        is_returned=False
    ),
    LostItem(
        id=5,
        item_name="충전기",
        found_place="강의실 203호",
        found_time="2025-03-15T13:00:00",
        is_returned=False
    ),
]

def get_items() -> list[LostItem]:
    return _items

def get_item_by_id(item_id: int) -> LostItem | None:
    for item in _items:
        if item.id == item_id:
            return item
    return None

def filter_items(returned: bool | None, place: str | None) -> list[LostItem]:
    result = _items

    if returned is not None:
        result = [item for item in result if item.is_returned == returned]

    if place is not None:
        result = [item for item in result if place in item.found_place]

    return result