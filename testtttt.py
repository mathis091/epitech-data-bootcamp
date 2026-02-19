import pandas as pd
import requests
from task01 import build_headers
from io import StringIO

url = 'https://en.wikipedia.org/wiki/List_of_wealthiest_Americans_by_net_worth'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

response = requests.get(url, headers=headers)
dfs = pd.read_html(StringIO(response.text))
df = dfs[0]

print(df.head())