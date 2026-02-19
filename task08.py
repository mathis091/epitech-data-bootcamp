import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

from task01 import get_html

def wiki_table_to_df(url):
    soup = get_html(url)
    table = soup.find("table", class_="wikitable")

    df = pd.read_html(StringIO(str(table)))[0]

    for col in ["Rank", "rank"]:
        if col in df.columns:
            df = df.drop(columns=col)

    return df

def wiki_chart(url, n = 5):
    if n <= 0:
        raise ValueError("n must be a positive integer")


    df = wiki_table_to_df(url)
    df = df.head(n)

    labels_col = df.columns[0]
    values_col = df.columns[1]

    labels = df[labels_col].astype(str)
    values = pd.to_numeric(df[values_col], errors="coerce")

    fig, ax = plt.subplots()
    ax.barh(labels, values)
    ax.set_xlabel(values_col)
    ax.set_title(f"Top {n} {labels_col} by {values_col}")
    plt.show()

    plt.close()

    return None