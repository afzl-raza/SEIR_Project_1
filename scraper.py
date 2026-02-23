import sys
import io
import requests
from bs4 import BeautifulSoup
from simhash import compute_simhash, count_common_bits

def get_clean_body(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        res = requests.get(url, headers=headers, timeout=10)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")
        
        # Target main content; fallback to body
        content = soup.find(id="mw-content-text") or soup.body
        if content:
            for tag in content(["script", "style"]):
                tag.decompose()
            return soup.title.string, content.get_text(separator=" ", strip=True)
    except Exception as e:
        print(f"Error while fetching page{url}: {e}")
    return None, None

def main():
    if len(sys.argv) != 3:
        print("Usage: python main_scraper.py <URL1> <URL2>")
        sys.exit(1)
    urls = [sys.argv[1], sys.argv[2]]
    hashes = []
    for i, url in enumerate(urls, 1):
        title, body = get_clean_body(url)
        if body:
            # 1. Compute Simhash and get word frequencies from our logic file
            s_hash, frequencies = compute_simhash(body)
            hashes.append(s_hash)

    # 3. Compare Simhashes if both were successful
    if len(hashes) == 2:
        common = count_common_bits(hashes[0], hashes[1])
        print(f"\n--- COMPARISON RESULT ---")
        print(f"Common Bits: {common} / 64")
        print(f"Similarity: {(common/64)*100:.2f}%")

if __name__ == "__main__":
    main()