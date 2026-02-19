from bs4 import BeautifulSoup
import json
from task01 import get_html

RATINGS = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

def scrape_books_details(category_url):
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

            href = article.find("h3").find("a")["href"]
            book_name = href.split("/")[-2]
            book_url = f"https://books.toscrape.com/catalogue/{book_name}/index.html"
            
            book_soup = get_html(book_url)

            description = ""
            desc_div = book_soup.find("div", id="product_description")
            if desc_div:
                description = desc_div.find_next_sibling("p").text.strip()

            quantity = 0
            reviews = 0
            table = book_soup.find("table", class_="table")
            if table:
                for row in table.find_all("tr"):
                    header = row.find("th").text.strip()
                    value = row.find("td").text.strip()

                    if header == "Availability":
                        quantity = int(value.split("(")[1].split(" ")[0])
                    elif header == "Number of reviews":
                        reviews = int(value)

            books.append({
                "title": title,
                "rating": rating,
                "price": price,
                "availability": availability,
                "description": description,
                "quantity": quantity,
                "reviews": reviews
            })

        next_btn = soup.find("li", class_="next")
        if next_btn:
            next_url = next_btn.find("a")["href"]
            base = category_url.rsplit("/", 1)[0]
            url = base + "/" + next_url
        else:
            url = None

    return json.dumps(books, indent=4)

root = 'https://books.toscrape.com/catalogue/category/books/'
con = scrape_books_details(f'{root}contemporary_38/index.html')
print(json.dumps(json.loads(con)[-1], indent=2))