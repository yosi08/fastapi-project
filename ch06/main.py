from fastapi import FastAPI, Depends, HTTPException
from models import DeviceCreate
from database import get_db
import sqlite3

app = FastAPI()


@app.post("/devices")
def create_device(device: DeviceCreate, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO devices (device_name, device_type, purchase_date) VALUES (?, ?, ?)",
        (device.device_name, device.device_type, str(device.purchase_date))
    )
    db.commit()
    return {"message": "기기가 성공적으로 등록되었습니다."}


@app.get("/devices")
def get_devices(rented: bool = None, type: str = None, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    query = "SELECT * FROM devices WHERE 1=1"
    params = []

    if rented is not None:
        query += " AND is_rented = ?"
        params.append(1 if rented else 0)

    if type:
        query += " AND device_type = ?"
        params.append(type)

    cursor.execute(query, params)
    return cursor.fetchall()


@app.get("/devices/{device_id}")
def get_device_by_id(device_id: int, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM devices WHERE id = ?", (device_id,))
    device = cursor.fetchone()

    if not device:
        raise HTTPException(status_code=404, detail="해당 id의 기기를 찾을 수 없습니다")

    return device


@app.put("/devices/{device_id}")
def rent_device(device_id: int, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT is_rented FROM devices WHERE id = ?", (device_id,))
    device = cursor.fetchone()

    if not device:
        return {"message": "해당 ID의 기기를 찾을 수 없습니다."}

    if device["is_rented"] == 1:
        return {"message": "이미 대여 중인 기기입니다. 대여가 불가능합니다."}

    cursor.execute("UPDATE devices SET is_rented = 1 WHERE id = ?", (device_id,))
    db.commit()
    return {"message": f"{device_id}번 기기 대여 상태가 변경되었습니다."}


@app.delete("/devices/{device_id}")
def delete_device(device_id: int, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("DELETE FROM devices WHERE id = ?", (device_id,))
    db.commit()
    return {"message": f"{device_id}번 기기 데이터가 삭제되었습니다."}