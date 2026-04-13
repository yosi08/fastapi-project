from fastapi import FastAPI, Depends, Query, HTTPException

app = FastAPI()


def check_admins(token: str = Query(...)):
    if token != "secure_token":
        raise HTTPException(status_code=401, detail="Invalid token")

    return {"role": "admin"}


@app.get("/check_admin")
def check_admin(user: dict = Depends(check_admins)):
    return {"message": "Welcome!", "user": user}