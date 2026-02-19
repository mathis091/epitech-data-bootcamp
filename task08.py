import requests

from bs4 import BeautifulSoup
from task01 import get_html
import io

import pandas as pd
import matplotlib.pyplot as plt



def wiki_table_to_df(url: str):
    soup=get_html(url)
    
    table=soup.find("table", {"class": "wikitable"})
 
    dfs=pd.read_html(io.StringIO(str(table)))
    df=dfs[0]
    
    for c in ["Rank", "rank"]:
        if c in df.columns:
            df=df.drop(columns=[c])
  
    return df

def wiki_chart(url:str, n: int = 5) -> None:
    assert n>0
    df=wiki_table_to_df(url)
    
    
    df_subset=df.head(n)

    ylabels = df_subset.iloc[:, 0].astype(str)      
    xvalues = pd.to_numeric(df_subset.iloc[:, 1], errors='coerce')  

    
    plt.figure(figsize=(10, 6))
    plt.barh(ylabels, xvalues)
    plt.gca().invert_yaxis()
    plt.tight_layout()
    
    plt.show()
   
    plt.close()
    return None