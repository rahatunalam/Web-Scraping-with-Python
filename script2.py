import requests
from bs4 import BeautifulSoup
import time

url = "https://example.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    titles = soup.find_all("h2")

    for title in titles:
        print(title.get_text(strip=True))

    time.sleep(2)

except requests.exceptions.RequestException as e:
    print("Request failed:", e)