from task01 import get_html

def list_all_links(url):
    soup = get_html(url)

    if soup is None:
        return []
    
    links = []

    for a in soup.find_all("a", href=True):
        links.append(a["href"])

    return links