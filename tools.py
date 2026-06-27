from duckduckgo_search import DDGS
import requests
from bs4 import BeautifulSoup


def search_web(query):
    """
    Search the web using DuckDuckGo.
    """

    results = []

    with DDGS() as ddgs:
        search_results = ddgs.text(query, max_results=5)

        for item in search_results:
            results.append(
                {
                    "title": item["title"],
                    "url": item["href"],
                    "snippet": item["body"],
                }
            )

    return results


def fetch_url(url):
    """
    Download and extract text from a webpage.
    """

    try:

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")

        text = "\n".join(
            p.get_text()
            for p in paragraphs
        )

        return text[:8000]

    except Exception as e:

        return f"Error: {e}"


def write_section(title, content):

    return f"# {title}\n\n{content}\n\n"