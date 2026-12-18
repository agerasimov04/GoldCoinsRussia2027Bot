import os
import json
import requests
from bs4 import BeautifulSoup

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

KEYWORDS = [
    "ушастая сова",
    "ушастая сова 100 рублей",
    "ушастая сова золото"
]

SITES = [
    "https://www.sberbank.ru",
    "https://www.vtb.ru",
    "https://www.gazprombank.ru",
    "https://www.rshb.ru"
]

STATE_FILE = "found.json"


def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": CHAT_ID,
            "text": text
        },
        timeout=20
    )

    response.raise_for_status()


def check_site(url):
    try:
        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        text = soup.get_text(
            " ",
            strip=True
        ).lower()

        return any(
            keyword in text
            for keyword in KEYWORDS
        )

    except requests.RequestException as e:
        print(f"Ошибка {url}: {e}")
        return False


def main():

    if os.path.exists(STATE_FILE):
        with open(
            STATE_FILE,
            encoding="utf-8"
        ) as f:
            found = json.load(f)
   
