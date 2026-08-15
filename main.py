from fastapi import FastAPI
from dotenv import load_dotenv
from supabase import create_client, Client
import os
from pydantic import BaseModel
from fastapi import HTTPException
load_dotenv()

supabase: Client = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Server running and connected to Supabase"}

class AuthBody(BaseModel):
    email: str
    password: str

@app.post("/auth/signup", status_code=201)
def signup(body: AuthBody):
    if not body.email or not body.password:
        raise HTTPException(status_code=400, detail="Bad Request")
    try:
        res = supabase.auth.sign_up({"email": body.email, "password": body.password})
        return res.user
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/auth/login")
def login(body: AuthBody):
    if not body.email or not body.password:
        raise HTTPException(status_code=400, detail="Bad Request")
    try:
        res = supabase.auth.sign_in_with_password({"email": body.email, "password": body.password})
        return {"access_token": res.session.access_token, "refresh_token": res.session.refresh_token}
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid login credentials")
    
    
from fastapi import Request, Response

@app.get("/public/info")
def public_info():
    return {"message": "Welcome stranger! This info is public."}

@app.get("/protected/profile")
def profile(request: Request):
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Access token required")
    token = auth_header.split(" ")[1]
    try:
        user_res = supabase.auth.get_user(token)
        user = user_res.user
        return {"id": user.id, "email": user.email, "created_at": user.created_at}
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")