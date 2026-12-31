from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from langchain_community.tools import DuckDuckGoSearchRun,ShellTool

wrapper=DuckDuckGoSearchAPIWrapper(region="us-en",max_results=10,time="m")
search=DuckDuckGoSearchRun(api_wrapper=wrapper)
shell_tool=ShellTool()
