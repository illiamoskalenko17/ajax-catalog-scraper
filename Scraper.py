import requests
import json
from bs4 import BeautifulSoup
import time

parsed_products = []
page = 1
seen_urls = set()

while(True):

     base_url = f"https://example.com/category/"
     url = base_url if page == 1 else f"{base_url}?page={page}"

     new_items_on_page = 0

     print(f"Scraping page: {page}...")

     headers = {
     "accept": "*/*",
     "accept-language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7,uk;q=0.6",
     "Cookie": "",
     "priority": "u=1, i",
     "referer": url,
     "sec-ch-ua": "\"Not-A.Brand\";v=\"99\", \"Google Chrome\";v=\"157\", \"Chromium\";v=\"157\"",
     "sec-ch-ua-mobile": "?0",
     "sec-ch-ua-platform": "\"Windows\"",
     "sec-fetch-dest": "empty",
     "sec-fetch-mode": "cors",
     "sec-fetch-site": "same-origin",
     "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36",
     "x-requested-with": "XMLHttpRequest",
     }

     response = requests.get(url, headers=headers, allow_redirects=False)

     json_data = response.json()

     print(response.status_code)

     html_list = json_data.get("data", {}).get("productTiles", [])

     if not html_list:
          break

     for el in html_list:
          soup = BeautifulSoup(el, "lxml")
          div = soup.find("div")
          if not div:
               continue

          data_status = div.get("data-status-product")
          if data_status in ("В наличии", "Заканчивается"):
               name = div.get("data-name")
               price = div.get("data-price")
               a_tag = soup.find("a")
               url_of_product = a_tag.get("href") if a_tag else None

               if url_of_product and url_of_product not in seen_urls:
                    seen_urls.add(url_of_product)

                    parsed_products.append({
                              "Name" : name,
                              "Price" : price,
                              "URL" : url_of_product,
                              "Status": data_status
                         })
                    new_items_on_page += 1
               
     if new_items_on_page == 0:
          break
          
     page += 1 

     time.sleep(2)
     
with open("Parsed_Data.json", "w", encoding="utf-8-sig") as file:
     json.dump(parsed_products, file, ensure_ascii=False, indent=4)
     print("---------- Success! ----------")
     print(f"---------- Saved {len(parsed_products)} items ----------")