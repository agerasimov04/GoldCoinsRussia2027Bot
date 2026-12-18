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

    requests.post(
        url,
        json={
            "chat_id": CHAT_ID,
            "text": text
        },
        timeout=20
    ).raise_for_status()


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
        with open(STATE_FILE, encoding="utf-8") as f:
            found = json.load(f)
    else:
        found = []

    for site in SITES:

        if check_site(site) and site not in found:

            send_message(
                "🪙 Найдено упоминание монеты!\n\n"
                "Ушастая сова\n"
                "Золото, 100 рублей, 2027\n\n"
                f"Сайт: {site}\n\n"
                "Проверь наличие и цену."
            )

            found.append(site)

    with open(
        STATE_FILE,
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            found,
            f,
            ensure_ascii=False,
            indent=2
        )


if __name__ == "__main__":
    send_message("✅ Артём, бот работает! 🪙")
    main()
