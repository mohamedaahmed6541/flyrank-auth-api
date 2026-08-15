from fastapi import FastAPI
from dotenv import load_dotenv
from supabase import create_client, Client
import os

load_dotenv()

supabase: Client = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Server running and connected to Supabase"}