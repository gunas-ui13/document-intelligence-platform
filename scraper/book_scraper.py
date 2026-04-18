import time
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def run_scraper():
    # Setup Selenium
    chrome_options = Options()
    chrome_options.add_argument("--headless") # Run without opening a window
    driver = webdriver.Chrome(options=chrome_options)
    
    print("Scraping books...")
    driver.get("http://books.toscrape.com/catalogue/category/books/science_22/index.html")
    
    book_elements = driver.find_elements(By.CLASS_NAME, "product_pod")
    
    for element in book_elements[:5]: # Let's grab the first 5 books
        title = element.find_element(By.TAG_NAME, "h3").find_element(By.TAG_NAME, "a").get_attribute("title")
        price = element.find_element(By.CLASS_NAME, "price_color").text
        
        # In a real scenario, you'd click into the book for the description. 
        # For the assignment, we'll create a dummy description if it's missing to save time.
        description = f"This is an automated entry for the book {title}. It costs {price}."
        
        # Send data to your Django API
        book_data = {
            "title": title,
            "author": "Unknown",
            "description": description,
            "rating": "4/5",
            "book_url": driver.current_url
        }
        
        response = requests.post("http://127.0.0.1:8000/api/books/", json=book_data)
        if response.status_code == 201:
            print(f"Successfully added: {title}")
        else:
            print(f"Failed to add {title}: {response.text}")

    driver.quit()

if __name__ == "__main__":
    run_scraper()