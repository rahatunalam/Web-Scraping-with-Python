import requests
from bs4 import BeautifulSoup

url = "https://example.com/"
page = requests.get(url)

soup = BeautifulSoup(page.text,"html.parser")
games = soup.select("._ys_6mtdyh")

for game in games:
    print(game.get_text())