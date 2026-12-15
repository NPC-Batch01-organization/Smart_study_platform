from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Smart Study Platform API")


class LoginRequest(BaseModel):
    email: str
    password: str


@app.get("/")
def health_check():
    return {"status": "online", "service": "Smart Study Platform Backend"}


@app.post("/api/login")
def login(payload: LoginRequest):
    if payload.email == "student@npc.edu" and payload.password == "study123":
        return {
            "message": "Login successful",
            "user": {"email": payload.email, "role": "student"},
        }
    raise HTTPException(status_code=401, detail="Invalid email or password")