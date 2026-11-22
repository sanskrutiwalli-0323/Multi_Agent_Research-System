import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from dotenv import load_dotenv
from langchain.tools import tool
from tavily import TavilyClient

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise ValueError("TAVILY_API_KEY is missing. Check your .env file.")

tavily = TavilyClient(api_key=api_key)


@tool
def web_search(query: str) -> str:
    """Search for recent news and reliable web sources.
    Return article titles, URLs, publication dates, and snippets.
    Always provide the complete query argument.
    """
    try:
        today = datetime.now().strftime("%Y-%m-%d")

        results = tavily.search(
            query=f"{query}. Find current and recent information as of {today}.",
            topic="news",
            time_range="week",
            max_results=8,
            search_depth="advanced"
        )

        articles = results.get("results", [])

        if not articles:
            return "No recent search results found. Try a broader query."

        output = []

        for article in articles:
            output.append(
                f"Title: {article.get('title', 'Unknown')}\n"
                f"URL: {article.get('url', 'No URL')}\n"
                f"Published date: "
                f"{article.get('published_date') or 'Not provided'}\n"
                f"Snippet: {article.get('content', '')[:500]}\n"
            )

        return "\n---\n".join(output)

    except Exception as e:
        return f"Web search failed: {type(e).__name__}: {e}"


@tool
def scrape_url(url: str) -> str:
    """Scrape readable article text from one complete HTTP or HTTPS URL."""

    if not url.startswith(("https://", "http://")):
        return "Invalid URL. A complete HTTP or HTTPS URL is required."

    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup([
            "script", "style", "nav", "footer",
            "header", "aside", "form"
        ]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)

        if not text:
            return f"No readable article text found at {url}"

        return f"Source URL: {url}\n\n{text[:6000]}"

    except Exception as e:
        return f"Could not scrape {url}: {type(e).__name__}: {e}"
