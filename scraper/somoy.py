import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_somoy():
    url = "https://www.somoynews.tv/news"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    data = []
    for h in soup.find_all("h4"):
        title = h.get_text(strip=True)
        if len(title) > 20:
            data.append({"text": title})

    return pd.DataFrame(data)