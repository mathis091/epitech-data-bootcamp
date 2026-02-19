import pandas as pd
from bs4 import BeautifulSoup

from task01 import get_html

def wiki_table_to_df(url):
    soup = get_html(url)
    table = soup.find("table", class_="wikitable")
    df = pd.read_html(str(table))[0]

    print(df[0])
    
    for col in ["Rank", "rank"]:
        if col in df.columns:
            df = df.drop(columns=col)
    
    return df

wiki_table_to_df("https://en.wikipedia.org/wiki/List_of_countries_by_seafood_consumption")

def wiki_chart(url, n = 5):
    df = wiki_table_to_df(url)
    return df.head(n)