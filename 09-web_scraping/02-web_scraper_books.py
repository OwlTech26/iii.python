### Scraping Multiple Web Pages ###
import requests
import bs4

def get_title(books):
     return [x.select('a')[1]['title'] for x in books]

base_url = 'https://books.toscrape.com/catalogue/page-{}.html'

# 1- Get the title of books with 2 stars rating
books_two_star = []

for n in range(1,51):
    source = requests.get(base_url.format(n))
    page_soup = bs4.BeautifulSoup(source.text,"lxml")
    books = page_soup.select(".product_pod")

    for book in books:
        if len(book.select(".star-rating.Two")) != 0:
            books_two_star.append(book)

print(len(books_two_star), get_title(books_two_star))

    

