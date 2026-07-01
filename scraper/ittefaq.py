import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_ittefaq():
    url = "https://www.ittefaq.com.bd/national"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    data = []
    for h in soup.find_all("h3"):
        title = h.get_text(strip=True)
        if len(title) > 20:
            data.append({"text": title})

    return pd.DataFrame(data)