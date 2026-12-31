from tools.search_tools import search, shell_tool
from tools.system_tools import system_status
from tools.app_tools import open_app
from tools.web_tools import open_website, search_youtube

tools=[search,shell_tool,system_status,open_app,search_youtube,open_website]

__all__ = [
    "search",
    "shell_tool",
    "system_status",
    "open_app",
    "open_website",
    "search_youtube",
    "tools",
]
