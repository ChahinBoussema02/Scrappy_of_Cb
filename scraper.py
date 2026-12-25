import sys

import requests
from bs4 import BeautifulSoup

def fetch_html(url):
    headers = {"User-Agent": "news-scraper-learning-project/0.1"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return response.text

def get_title(soup):
    heading = soup.find("h2")
    if heading is None:
        return None
    return heading.get_text().strip()

def get_author(soup):
    box = soup.find(class_ = "contributor-name")
    if box is None:
        return None
    link = box.find("a")
    if link is None:
        return None
    return link.get_text().strip()

def get_date(soup):
    box = soup.find(class_ = "post-date")
    if box is None:
        return None
    link = box.find("a")
    if link is None:
        return None
    return link.get_text().strip()

def get_content(soup):
    article = soup.find(class_ = "entry")
    if article is None:
        return None
    paragraphs = []
    for p in article.find_all("p"):
        paragraphs.append(p.get_text().strip())
    if not paragraphs:
        return None
    return "\n\n".join(paragraphs)

def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scraper.py ARTICLE_URL")

    url = sys.argv[1]
    try:
        html = fetch_html(url)
    except requests.RequestException as error:
        sys.exit(f"Could not download the page: {error}")

    soup = BeautifulSoup(html, "html.parser")
    title = get_title(soup)
    content = get_content(soup)
    if title is None or content is None:
        sys.exit("No article found on this page.")
    print(title)
    print("Author:", get_author(soup) or "Unknown")
    print("Date:", get_date(soup) or "Unknown")
    print()
    print(content)

if __name__ == "__main__":
    main()

