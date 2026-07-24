import requests
from bs4 import BeautifulSoup
from urllib.parse import quote


BASE_URL = "https://mdcomputers.in/"


def search_products(search_term):
    url = (
        f"{BASE_URL}?route=product/search&search={quote(search_term)}"
    )

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/125.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    product_cards = soup.select(".product-layout")

    for card in product_cards:
        name = ""

        title = card.select_one(".caption h4 a")
        if title:
            name = title.get_text(strip=True)
            product_url = title.get("href")
        else:
            product_url = ""

        price = ""
        price_tag = card.select_one(".price")
        if price_tag:
            price = " ".join(price_tag.stripped_strings)

        image = ""
        img = card.select_one("img")
        if img:
            image = img.get("src")

        products.append({
            "name": name,
            "price": price,
            "url": product_url,
            "image": image
        })

    return products


if __name__ == "__main__":
    term = "external harddrive"

    products = search_products(term)

    print(f"Found {len(products)} products\n")

    for i, p in enumerate(products, 1):
        print(f"{i}. {p['name']}")
        print(f"Price : {p['price']}")
        print(f"URL   : {p['url']}")
        print(f"Image : {p['image']}")
        print("-" * 80)
