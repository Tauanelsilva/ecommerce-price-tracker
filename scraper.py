import requests
from bs4 import BeautifulSoup
import time
from database import init_db, insert_product

BASE_URL = "https://books.toscrape.com/catalogue/category/books/science_22/index.html"

def scrape_science_books():
    """Scrapes books from the 'Science' category on books.toscrape.com"""
    print("Starting scraping process...")
    try:
        response = requests.get(BASE_URL)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching URL: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')

    init_db()
    count = 0

    for book in books:
        # Title
        title = book.h3.a['title']
        
        # Price (remove '£' symbol and convert to float)
        price_str = book.find('p', class_='price_color').text
        price = float(price_str.replace('£', '').strip())
        
        # Availability
        availability = book.find('p', class_='instock availability').text.strip()
        
        # Rating (classes: star-rating One/Two/Three/Four/Five)
        rating_class = book.p['class']
        rating = rating_class[1] if len(rating_class) > 1 else "None"
        
        insert_product(title, price, availability, rating)
        count += 1
        
    print(f"Scraping completed. {count} items saved to database.")

if __name__ == "__main__":
    scrape_science_books()
