"""
Task 12: Website Web Scraper with Error Handling and Rate Limiting
Description:
A safe and ethical web scraper that:
- Checks robots.txt before scraping
- Adds delay to prevent frequent requests
- Handles common network and HTTP errors gracefully
- Saves the HTML content to a file
"""

import requests
import time
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

# -------------------------------
# CONFIGURATION
# -------------------------------
URL = "https://books.toscrape.com"       # Change this to your target URL
OUTPUT_FILE = "output.txt"
RATE_LIMIT_DELAY = 2  # seconds delay before fetching the page


def check_robots(url):
    """Check if scraping is allowed via robots.txt"""
    print(f"[INFO] Checking robots.txt for {url}")
    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

    rp = RobotFileParser()
    try:
        rp.set_url(robots_url)
        rp.read()
        allowed = rp.can_fetch("*", url)
        return allowed
    except Exception as e:
        print(f"[WARNING] Could not read robots.txt ({e}). Assuming disallowed.")
        return False


def fetch_page(url):
    """Fetch page content with error handling"""
    try:
        print(f"[INFO] Waiting {RATE_LIMIT_DELAY} seconds before sending request...")
        time.sleep(RATE_LIMIT_DELAY)

        response = requests.get(url, timeout=10)
        response.raise_for_status()  # raise HTTPError for bad responses

        return response.text

    except requests.exceptions.Timeout:
        print("[ERROR] Request timed out.")
    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("[ERROR] Connection Error.")
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
    return None


def save_content(content, filename):
    """Save the scraped HTML content to a file"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[INFO] Content saved to {filename}")


def main():
    """Main scraping workflow"""
    # Step 1: Check robots.txt
    allowed = check_robots(URL)

    if not allowed:
        print("[DENIED] Scraping not permitted by robots.txt.")
        return

    print("[ALLOWED] Scraping permitted. Fetching page...")

    # Step 2: Fetch page content
    html_content = fetch_page(URL)

    if html_content:
        print(f"[SUCCESS] Fetched {URL} ({len(html_content)} bytes)")
        save_content(html_content, OUTPUT_FILE)
    else:
        print("[FAILED] Could not fetch the content.")


if __name__ == "__main__":
    main()
