from task01 import get_html

def scrape_title(url):
    soup = get_html(url)

    if soup is None:
        return ""

    title = soup.find("title")

    if title is None:
        return ""
    
    return title.text.strip()

print(scrape_title("https://www.wikipedia.org"))