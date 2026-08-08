from langchain.tools import tool
from dotenv import load_dotenv
from tavily import TavilyClient

import os
import re
import requests
import trafilatura

from bs4 import BeautifulSoup
from readability import Document

# Load environment variables
load_dotenv()

# Initialize Tavily client
tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def web_search(query: str) -> str:
    """
    Search the web for recent and reliable information on a topic.
    Returns the top search results with title, URL, and snippet.
    """

    try:
        results = tavily.search(
            query=query,
            max_results=5
        )

        output = []

        for r in results["results"]:
            output.append(
                f"""
Title   : {r.get("title", "N/A")}
URL     : {r.get("url", "N/A")}
Snippet : {r.get("content", "N/A")[:300]}
"""
            )

        return "\n------------------------------\n".join(output)

    except Exception as e:
        return f"Web search failed: {str(e)}"


@tool
def scrape_url(url: str) -> str:
    """
    Scrape and extract clean readable content from a webpage.

    Extraction Strategy:
    1. Trafilatura (best for blogs/articles)
    2. Readability + BeautifulSoup
    3. BeautifulSoup fallback
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/",
    }

    try:
        # ---------------------------
        # Download webpage
        # ---------------------------
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        html = response.text

        # =========================================================
        # Strategy 1 : Trafilatura
        # =========================================================

        extracted = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=False
        )

        if extracted and len(extracted.strip()) > 200:
            cleaned = re.sub(r"\s+", " ", extracted)
            return cleaned[:5000]

        # =========================================================
        # Strategy 2 : Readability + BeautifulSoup
        # =========================================================

        doc = Document(html)
        clean_html = doc.summary()

        soup = BeautifulSoup(clean_html, "html.parser")

        for tag in soup([
            "script",
            "style",
            "nav",
            "header",
            "footer",
            "aside",
            "form"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        if text and len(text.strip()) > 200:
            cleaned = re.sub(r"\s+", " ", text)
            return cleaned[:5000]

        # =========================================================
        # Strategy 3 : Full Page Extraction
        # =========================================================

        soup = BeautifulSoup(html, "html.parser")

        for tag in soup([
            "script",
            "style",
            "nav",
            "header",
            "footer",
            "aside",
            "form"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        cleaned = re.sub(r"\s+", " ", text)

        if cleaned:
            return cleaned[:5000]

        return "Could not extract meaningful content."

    except requests.exceptions.Timeout:
        return "Request timed out."

    except requests.exceptions.HTTPError as e:
        return f"HTTP Error: {e}"

    except requests.exceptions.RequestException as e:
        return f"Request failed: {e}"

    except Exception as e:
        return f"Could not scrape URL: {e}"