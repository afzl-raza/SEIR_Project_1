'''A single page handling script that will print the title, body and links of a page...
    Printing only the top 10 url becaus of the terminal buffer limits...'''
''' If want to get the full page document just run the command   
    python fetch_page.py https://en.wikipedia.org/wiki/Amit_Singhal > output.txt '''

import sys
import io
import requests
from bs4 import BeautifulSoup

def main():
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    #Check if URL is provided
    if len(sys.argv) != 2:
        print("Usage: python fetch_page.py <URL>")
        sys.exit(1)

    url = sys.argv[1]

    # Set proper User-Agent to avoid blocked by the url
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    # Using try and except to handle runtime errors...
    try:
        response = requests.get(url,headers=headers)
    except requests.exceptions.RequestException as e:
        print("Error fetching page:", e)
        sys.exit(1)

    # Check status. 200 means successfully fetched page content.
    if response.status_code != 200:
        print("Failed to fetch page. Status code:", response.status_code)
        sys.exit(1)
    print(response.status_code)
    print(response.headers.get("Content-Type"))
    #Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Print Page Title
    print("\n--- PAGE TITLE ---")
    if soup.title:
        print("TITLE:")
        print(f"---PAGE TITLE ---\n{soup.title.string if soup.title else 'No Title'}\n")
    else:
        print("No title found")

    # 🔹 Print Page Body Text
    print("\n---PAGE BODY TEXT---")
    body = soup.body
    if body:
        print(body.get_text(separator="\n", strip=True))
    else:
        print("No body found")
    content = soup.find(id="mw-content-text")
    
    print("=== MAIN ARTICLE TEXT (First 500 chars) ===")
    if content:
        # We strip out scripts/styles before getting text
        for script_or_style in content(["script", "style"]):
            script_or_style.decompose()
        
        # Get text, focusing on paragraph tags for cleaner output
        paragraphs = content.find_all('p')
        full_text = "\n".join([p.get_text(strip=True) for p in paragraphs])
        print(full_text[:] + "...") 
    else:
        print("Main content not found.")
    # 🔹 Print All Links
    print("\n---ALL LINKS---")
    links = soup.find_all("a", href=True)

    for link in links[:10]:
        print(link["href"])

if __name__ == "__main__":
    main()