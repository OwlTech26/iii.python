### Required Pckages ###
# 1. pip install requests
# 2. pip install lxml
# 3. pip install bs4

### 1. Get full source file and save to a text file ###
UPDATE_SOURCE = False
SOURCE_FILE = "09-web_scraping/source.html"
IMG_FILE = "09-web_scraping/neumann.jpg"
ENCODING = "utf-8"

import requests
if UPDATE_SOURCE == True:
    web_page = requests.get("https://hu.wikipedia.org/wiki/Neumann_János")
    with open(SOURCE_FILE, "w", encoding=ENCODING) as f:
        f.write(web_page.text)


### 1. Grabbing Elements ###
import bs4
with open(SOURCE_FILE, "r", encoding=ENCODING) as f:
    source = f.read()

soup = bs4.BeautifulSoup(source,"lxml")
print(soup.select('title'))
print(soup.select('title')[0].getText())

for item in soup.select('.mw-list-item'):
    print(item.text)

### 2. Download images ###
print("------")
img_src = 'https:' + soup.select('.mw-file-element')[0]['src']
print(img_src)
img_src = 'https://upload.wikimedia.org/wikipedia/commons/d/d6/JohnvonNeumann-LosAlamos.jpg'
img_link = requests.get(img_src)

with open(IMG_FILE, "wb") as f:
    f.write(img_link.content)
    