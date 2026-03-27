import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

def scrape_books():
    # Practice website URL
    url = "http://books.toscrape.com/catalogue/page-1.html"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    print("Scraping data from website...")
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    books_data = []
    # Har book 'product_pod' class ke andar hoti hai
    for book in soup.find_all('article', class_='product_pod'):
        title = book.h3.a['title']
        price = float(book.find('p', class_='price_color').text.replace('£', ''))
        rating = book.p['class'][1] # e.g. 'Three', 'Four'
        
        books_data.append([title, price, rating])
    
    # Folder create karna agar nahi hai toh
    if not os.path.exists('data'):
        os.makedirs('data')
        
    # CSV file mein save karna
    df = pd.DataFrame(books_data, columns=['Title', 'Price', 'Rating'])
    df.to_csv('data/books_data.csv', index=False)
    print("Task 1 Complete: Data saved in 'data/books_data.csv'")

if __name__ == "__main__":
    scrape_books()