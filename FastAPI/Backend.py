
import os
from pathlib import Path

import requests
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr

# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / "FastAPI" / ".env")

GOOGLE_SCRIPT_URL = os.getenv("GOOGLE_SCRIPT_URL")


# ==========================================
# INITIALIZE FASTAPI
# ==========================================

app = FastAPI(title="Portfolio Website Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# CONTACT FORM MODEL
# ==========================================

class ContactForm(BaseModel):
    name: str
    email: EmailStr
    message: str


# ==========================================
# HOMEPAGE
# ==========================================

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "index.html")


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "Portfolio Backend is running"
    }


# ==========================================
# CONTACT ENDPOINT INFO
# ==========================================

@app.get("/contact")
def contact_endpoint_info():
    return {
        "status": "success",
        "message": "Contact endpoint is available"
    }


# ==========================================
# SUBMIT CONTACT FORM
# ==========================================

@app.post("/contact")
def submit_contact(data: ContactForm):

    # Check Google Apps Script URL
    if not GOOGLE_SCRIPT_URL:
        return {
            "status": "error",
            "message": "Google Script URL is not configured"
        }

    try:
        # Send contact form data to Google Apps Script
        response = requests.post(
            GOOGLE_SCRIPT_URL,
            data={
                "name": data.name,
                "email": data.email,
                "message": data.message
            },
            timeout=30,
            allow_redirects=True
        )

        response.raise_for_status()

        # Read Google Apps Script response
        response_text = response.text.strip()

        print("Google Script HTTP Status:", response.status_code)
        print("Google Script Response:", response_text[:1000])

        # Handle plain-text success response
        if response_text.lower() == "success":
            return {
                "status": "success",
                "message": "Your message has been sent successfully!"
            }

        # Handle JSON response if Google returns JSON
        try:
            script_response = response.json()

        except ValueError:
            return {
                "status": "error",
                "message": "Google Script returned an unexpected response"
            }

        # Check JSON success response
        if script_response.get("status") == "success":
            return {
                "status": "success",
                "message": "Your message has been sent successfully!"
            }

        # Handle Google Apps Script error
        return {
            "status": "error",
            "message": script_response.get(
                "message",
                "Google Script could not send the email"
            )
        }

    # Timeout error
    except requests.Timeout as e:
        print("Google Script Timeout:", str(e))

        return {
            "status": "error",
            "message": "Google Script request timed out"
        }

    # Connection error
    except requests.ConnectionError as e:
        print("Google Script Connection Error:", str(e))

        return {
            "status": "error",
            "message": "Could not connect to Google Apps Script"
        }

    # HTTP error
    except requests.HTTPError as e:
        print("Google Script HTTP Error:", str(e))

        return {
            "status": "error",
            "message": "Google Apps Script returned an HTTP error"
        }

    # Other request errors
    except requests.RequestException as e:
        print("Google Script Request Error:", str(e))

        return {
            "status": "error",
            "message": "Google Script request failed"
        }


# ==========================================
# SERVE FRONTEND FILES
# CSS, IMAGES, JAVASCRIPT
# ==========================================

app.mount(
    "/",
    StaticFiles(
        directory=str(BASE_DIR),
        html=True
    ),
    name="portfolio"
)
