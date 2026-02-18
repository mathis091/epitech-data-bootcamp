import random
from task00 import normalize_url
from task01 import get_html
from task02 import scrape_title

def tarzan(
        url,
        n,
        *,
        seed = None,
):
    if seed is not None:
        random.seed(seed)

    url = normalize_url(url)

    titles = []

    for _ in range(n):
        soup = get_html(url)

        title = scrape_title(url)
        titles.append(title)

        content = soup.find("div", id="mw-content-text")

        links = []

        for a in content.find_all("a", href=True):
            href = a["href"]

            if href.startswith("/wiki/") and ":" not in href:
                links.append("https://en.wikipedia.org" + href)

        url = random.choice(links)

    return titles

titles = tarzan("https://en.wikipedia.org/wiki/Web_scraping", 5, seed=42)
print(titles)