from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper


def web_search_tool():
    wrapper = DuckDuckGoSearchAPIWrapper(backend="html", max_results=3)
    return DuckDuckGoSearchRun(api_wrapper=wrapper)
