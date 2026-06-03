from playwright.sync_api import sync_playwright
from db import *
import json
import threading 
create_table() # Ensure the table is created before inserting data 
def parser(data): 
    json_data = json.loads(data) 
    data = json_data.get("props", {}).get("pageProps", {}).get("product", {})
    online_heirs = data.get("onlineHeirs", [])
    product_name = data.get("name")
    category = None 
    if online_heirs:
        category = online_heirs[0].get("category") 
        sub_category = online_heirs[0].get("subCategory")
    output ={ "product_name": product_name, "category": category, "sub_category": sub_category } 
    insert_data( output["product_name"], output["category"], output["sub_category"] ) 
        # print(output) 
rows = fetch_url()
with sync_playwright() as p:
    browser = p.chromium.launch(
        channel="chrome", 
        headless=False,
        args=[
        "--disable-blink-features=AutomationControlled",
        # "--blink-settings=imagesEnabled=false", 
        ]
    )
    page = browser.new_page() 
    # page.goto("https://www.coles.com.au/product/nescafe-cookie-dough-iced-latte-coffee-sachets-8-pack-120g-1508292") 
    # json_data = page.locator("script#__NEXT_DATA__").text_content() # 
    # print(json_data) # 
    # with open("data.json", "w", encoding="utf-8") as f: 
    #     f.write(json_data) # 
    
    # parser(json_data) 
    for row in rows: 
        url_id = row[0] # id column
        url = row[1]
        status = row[2]

        if status != "pending":
            continue
        print(f"Processing: {url}") 
        page.goto(url)
        page.wait_for_timeout(2000)
        json_data = page.locator("script#__NEXT_DATA__").text_content() 
        if json_data: 
            parser(json_data)
            update_status(url_id)
            
input("Press Enter to exist...") 
browser.close()