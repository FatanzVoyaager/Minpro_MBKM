import requests

TOKEN = "7797405474:AAGsfBvGx2ybzJSin9bb8hry6BVlLWc1L10"
CHAT_ID = "6093987760"

def send_alert(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    res = requests.post(url, data={"chat_id": CHAT_ID, "text": msg})
    print("Telegram Status:", res.status_code)
