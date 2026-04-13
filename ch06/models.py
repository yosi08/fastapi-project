from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Literal


class DeviceCreate(BaseModel):
    device_name: str = Field(..., min_length=2, max_length=30)
    device_type: Literal["노트북", "태블릿"]
    purchase_date: datetime