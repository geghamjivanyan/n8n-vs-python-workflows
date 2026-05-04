import os

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Load Telegram credentials from environment variables
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

app = FastAPI()


# Request body schema: expects a single "message" field
class Alert(BaseModel):
    message: str


@app.post("/alert")
def send_alert(alert: Alert):
    # Make sure the bot is configured before trying to send anything
    if not BOT_TOKEN or not CHAT_ID:
        raise HTTPException(status_code=500, detail="Telegram credentials are not configured")

    # Telegram Bot API endpoint for sending messages
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": alert.message}

    try:
        # Send the message via Telegram's HTTP API
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
    except requests.RequestException as exc:
        # Surface network/HTTP errors as a 502 to the caller
        raise HTTPException(status_code=502, detail=f"Failed to send Telegram message: {exc}")

    return {"status": "ok", "sent": alert.message}
