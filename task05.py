from task01 import get_html

def count_paragraph_links(url):
    soup = get_html(url)

    if soup is None:
        return 0
    
    count = 0

    for p in soup.find_all("p"):
        for link in p.find_all("a"):
            count += 1

    return count