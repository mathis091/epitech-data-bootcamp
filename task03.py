from task01 import get_html

def scrape_paragraph(url):
    soup = get_html(url)

    if soup is None:
        return ""

    for p in soup.find_all("p"):
        length = p.text.strip()
        if len(length) > 0:
            return str(p)      