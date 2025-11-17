import requests
import time
import os
from bs4 import BeautifulSoup

TELEGRAM_BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_USERNAME = os.getenv("CHANNEL_ID")  # Like @SAIDAUPDATES
FACEBOOK_PAGE = "https://www.facebook.com/61551118971769"

LAST_POST_ID = None

def get_latest_facebook_post():
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(FACEBOOK_PAGE, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    posts = soup.find_all("div")
    texts = []

    for p in posts:
        if p.text.strip() != "":
            texts.append(p.text.strip())

    if len(texts) == 0:
        return None, None

    latest = texts[0][:2000]  # Telegram limit
    return "1", latest  # Fake ID because FB obfuscates IDs

def send_to_telegram(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_USERNAME,
        "text": text
    }
    requests.post(url, data=payload)

def main():
    global LAST_POST_ID
    while True:
        try:
            post_id, text = get_latest_facebook_post()
            if post_id and post_id != LAST_POST_ID:
                send_to_telegram(text)
                LAST_POST_ID = post_id
                print("Posted new update.")
        except Exception as e:
            print("Error:", e)

        time.sleep(20)

if __name__ == "__main__":
    main()