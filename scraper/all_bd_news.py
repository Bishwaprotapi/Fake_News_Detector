import pandas as pd

from prothomalo import scrape_prothomalo
from jugantor import scrape_jugantor
from ittefaq import scrape_ittefaq
from somoy import scrape_somoy
from itv import scrape_itv

def collect_all_bd_news():
    dfs = []

    try:
        dfs.append(scrape_prothomalo())
    except:
        print("Prothom Alo failed")

    try:
        dfs.append(scrape_jugantor())
    except:
        print("Jugantor failed")

    try:
        dfs.append(scrape_ittefaq())
    except:
        print("Ittefaq failed")

    try:
        dfs.append(scrape_somoy())
    except:
        print("Somoy failed")

    try:
        dfs.append(scrape_itv())
    except:
        print("ITV failed")

    all_news = pd.concat(dfs, ignore_index=True)
    all_news.drop_duplicates(inplace=True)

    all_news.to_csv("../data/bd_scraped_news.csv", index=False)
    print("✅ All BD news collected")

if __name__ == "__main__":
    collect_all_bd_news()