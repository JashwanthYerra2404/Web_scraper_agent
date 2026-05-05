from bs4 import BeautifulSoup
import requests

def scrape_url(url):
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    # Parse the html
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.string if soup.title else "NO TITLE"
    # Extracting whole text and then all the lines and deleting all the empty lines.
    text = soup.get_text()
    lines = [line.strip() for line in text.splitlines()]
    cleaned = "\n".join(line for line in lines if line)

    truncated = " ".join(cleaned.split()[:3000])

    return f"Title: {title}\n\n{truncated}"

