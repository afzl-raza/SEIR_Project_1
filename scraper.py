'''A single page handling script that will print the title, body and links of a page...
    Printing only the top  url becaus of the terminal buffer limits...'''
''' If want to get the full page document just run the command   
    python fetch_page.py https://en.wikipedia.org/wiki/Amit_Singhal > output.txt '''
import sys
import time
import io
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def normalize_url(url):
    if not url.startswith("http"):
        url = "https://" + url
    return url

def main():
    if len(sys.argv) != 2:
        print("Usage: python fetch_page.py <URL>")
        sys.exit(1)

    page_link = normalize_url(sys.argv[1])

    # Setting up Chrome options
    browse_options = Options()
    browse_options.add_argument("--headless") 
    browse_options.add_argument("--disable-gpu")
    browse_options.add_argument("--no-sandbox")
    browser_driver = webdriver.Chrome(options=browse_options)

    try:
        browser_driver.get(page_link)
        time.sleep(5)

        print("\n--- PAGE TITLE ---")
        print(browser_driver.title)

        print("\n--- PAGE BODY TEXT ---")
        body = browser_driver.find_element(By.TAG_NAME, "body")
        print(body.text)

        print("\n--- TOP LINKS ---")
        links = browser_driver.find_elements(By.TAG_NAME, "a")
        for link in links:
            href = link.get_attribute("href")
            if href:
                print(href)
    except Exception as e:
        print("Error:", e)

    finally:
        browser_driver.quit()

if __name__ == "__main__":
    main()