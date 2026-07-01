import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_itv():
    url = "https://www.itvbd.com/national"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    data = []
    for h in soup.find_all("h3"):
        title = h.get_text(strip=True)
        if len(title) > 20:
            data.append({"text": title})

    return pd.DataFrame(data)