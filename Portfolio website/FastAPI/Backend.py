from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
import requests

app = FastAPI(title="Portfolio Contact Backend")

# CORS (frontend se request allow karne ke liye)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # local + production
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔴 Google Apps Script Web App URL
GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbwgLaKD4E3rYodmhbQVj_CNz70p77PA-AtOfiJCUTSZ1SnIsxSH6fxuiu77t18wT-UQ/exec"


# Request body model
class ContactForm(BaseModel):
    name: str
    email: EmailStr
    message: str


@app.post("/contact")
def submit_contact(data: ContactForm):
   

    try:
        # Google Apps Script call
        response = requests.post(
            GOOGLE_SCRIPT_URL,
            data={
                "name": data.name,
                "email": data.email,
                "message": data.message
            },
            timeout=5   # IMPORTANT: hang hone se bachata hai
        )

        # Apps Script ne response diya
        if response.status_code == 200:
            return {
                "status": "success",
                "message": "Form submitted successfully"
            }

        # Agar Apps Script error
        return {
            "status": "error",
            "message": "Google Script error"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
