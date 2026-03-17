"""The scraping module"""

from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup


def get_links(page_url):
    """Fetches a page and prints all valid links."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    }

    try:
        # 1. Fetch content
        response = requests.get(page_url, headers=headers, timeout=10)
        response.raise_for_status()

        # 2. Parse HTML
        soup = BeautifulSoup(response.content, "lxml")

        # 3. Extract and Process Links
        links = soup.find_all("a", href=True)

        print(f"--- Found {len(links)} links on {page_url} ---\n")

        for link in links:
            href = link.get("href")

            # Use urljoin to turn relative links (/wiki/...) into absolute links
            full_url = urljoin(page_url, href)

            # Clean filtering: only show web links (ignore jumps/anchors like #cite)
            if full_url.startswith("http") and "#" not in href:
                print(full_url)

    except requests.RequestException as e:
        print(f"Network error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def main():
    """The main function"""
    target_url = "https://en.wikipedia.org/wiki/Platypus"
    get_links(target_url)


if __name__ == "__main__":
    main()
