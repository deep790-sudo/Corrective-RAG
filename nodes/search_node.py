from langchain_core.documents import Document
from tools.search_tool import web_search_tool


def web_search(state):
    search_query = state.get("search_query", state["question"])
    documents = list(state.get("documents", []))

    try:
        docs = web_search_tool().invoke({"query": search_query})
        if docs:
            web_results = Document(
                page_content=docs,
                metadata={"source": "Web Search"},
            )
            documents.append(web_results)
    except Exception:
        return {"documents": documents}

    return {"documents": documents}
