import requests
from bs4 import BeautifulSoup
import csv

def scrape_books(url, output_file):
    """
    Scrape book names, prices, and ratings from the given URL and save to CSV.
    """
    response = requests.get(url)
    if response.status_code != 200:
        print("Failed to retrieve the webpage.")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')

    # Open CSV file for writing
    with open(output_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Name', 'Price', 'Rating'])  # Header

        for book in books:
            name = book.h3.a['title']
            price = book.find('p', class_='price_color').text.strip()
            rating_class = book.find('p', class_='star-rating')['class']
            rating = rating_class[1] if len(rating_class) > 1 else "Not Rated"

            writer.writerow([name, price, rating])

    print(f"✅ Data saved to {output_file}")

def main():
    url = "http://books.toscrape.com/"
    output_csv = "books_data.csv"
    scrape_books(url, output_csv)

if __name__ == "__main__":
    main()
