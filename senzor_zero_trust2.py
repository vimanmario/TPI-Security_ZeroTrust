import requests
import random
import time

SERVER_URL = "http://127.0.0.1:5000/send_data"

SENZOR_ID = "senzor2"
TOKEN = "token456"

while True:
    temperatura = round(20 + random.uniform(-5, 5), 2)
    payload = {
        "id": SENZOR_ID,
        "temperature": temperatura,
        "token": TOKEN
    }
    try:
        r = requests.post(SERVER_URL, json=payload)
        if r.status_code == 200:
            print(f"[INFO] Senzor {SENZOR_ID} a trimis: {temperatura}°C")
        else:
            print(f"[WARNING] Senzor {SENZOR_ID} nerecunoscut: {r.json()}")
    except Exception as e:
        print(f"[ERROR] {e}")
    time.sleep(2)
