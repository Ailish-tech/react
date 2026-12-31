import webbrowser
from urllib.parse import quote
from langchain_community.tools import tool


@tool(return_direct=True)
def open_website(url: str) -> str:
    """Open a website in the default browser."""

    allowed_domains = [
        "youtube.com",
        "www.youtube.com",
        "google.com",
        "www.google.com"
    ]

    from urllib.parse import urlparse

    parsed = urlparse(url)

    if parsed.scheme != "https" or parsed.hostname not in allowed_domains:
        return "Website not allowed."

    webbrowser.open(url)

    return f"Done. Opened {url} in the browser."


@tool(return_direct=True)
def search_youtube(query: str) -> str:
    """Search for a video on YouTube."""

    url = "https://www.youtube.com/results?search_query=" + quote(query)

    webbrowser.open(url)

    return f"Done. Opened YouTube search results for '{query}' in the browser."
