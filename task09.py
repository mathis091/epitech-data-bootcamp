from bs4 import BeautifulSoup
import json
from task00 import build_headers, normalize_url
from task01 import get_html

RATINGS = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

def scrape_books(category_url):
    books = []
    url = category_url

    while url:    
        soup = get_html(url)

        for article in soup.find_all("article", class_="product_pod"):
            title = article.find("h3").find("a")["title"]

            star = article.find("p", class_="star-rating")
            rating = RATINGS.get(star["class"][1])

            price_text = article.find("p", class_="price_color").text
            price = float(price_text.replace("£", "").replace("Â", ""))

            availability_text = article.find("p", class_="availability").text.strip()
            availability = "In stock" in availability_text

            books.append({
                "title": title,
                "rating": rating,
                "price": price,
                "availability": availability
            })

        next_btn = soup.find("li", class_="next")
        if next_btn:
            next_url = next_btn.find("a")["href"]
            base = category_url.rsplit("/", 1)[0]
            url = base + "/" + next_url
        else:
            url = None

    return json.dumps(books, indent=4)