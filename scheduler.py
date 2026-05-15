import schedule
import time
import requests
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

def send_notification(message):
    payload = {
        "content": message,
        "username": "Spidey Bot"
    }
    res = requests.post(WEBHOOK_URL, json=payload)
    now = datetime.now().strftime('%H:%M:%S')
    print(f"[{now}] status: {res.status_code}")

def morning_message():
    send_notification("Good morning! Let's do our best today!")

def evening_message():
    send_notification("Good work today! Let's review what we learned!")

# Test: every 10 seconds
schedule.every(10).seconds.do(send_notification, "Scheduled notification test...")

# Production (commented out)
# schedule.every().day.at("08:00").do(morning_message)
# schedule.every().day.at("21:00").do(evening_message)

print("Scheduler started! (Ctrl+C to stop)")
while True:
    schedule.run_pending()
    time.sleep(1)
