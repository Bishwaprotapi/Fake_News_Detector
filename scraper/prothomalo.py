import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_prothomalo():
    url = "https://www.prothomalo.com/bangladesh"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    data = []
    for h in soup.find_all("h3"):
        title = h.get_text(strip=True)
        if len(title) > 20:
            data.append({"text": title, "label": 1})

    return pd.DataFrame(data)