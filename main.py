import requests
from bs4 import BeautifulSoup
import json


link = "https://quotes.toscrape.com"
response = requests.get(link).text
soup = BeautifulSoup(response, 'lxml')

quotes_data = []

blocks = soup.find_all('div', class_="quote")

for block in blocks:
    text = block.find('span', class_='text').text
    author = block.find('small', class_='author').text

    quotes_data.append({
        "quote": text,
        "author": author
    })

for item in quotes_data:
    with open('results.json', 'w' , encoding = 'utf-8') as f:
        json.dump(quotes_data, f, ensure_ascii=False, indent=4)
        

