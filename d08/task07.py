import requests
from task00 import normalize_url, build_headers
from bs4 import BeautifulSoup
from task01 import get_html
import os
import random



def tarzan(
    url:str,
    n:int,
    *,
    seed: int | None = None
) ->list[str]:
    
    liste_title=[]
    
    
    if seed is not None:
        random.seed(seed)
        
    for _ in range(n):
        
        soup=get_html(url)
        
        if soup is None:
            break 
        
        if soup.title:
            liste_title.append(soup.title.get_text().strip())
            
            
        divspe = soup.find(id="mw-content-text")
        if divspe is None:
            divspe = soup.find(id="bodyContent")
        
        if divspe is None:
            break
        
        
        liste_link=[]
        for link in divspe.find_all('a'):
            href=link.get('href')
            if href and href.startswith('/wiki/') and ':' not in href:
                liste_link.append(href)
                
        if liste_link:
            path=random.choice(liste_link)
            url="https://en.wikipedia.org" + path
        else:
            break
        
    return liste_title