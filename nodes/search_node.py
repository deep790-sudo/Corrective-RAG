from tools.search_tool import web_search_tool
from langchain_core.documents import Document


def web_search(state):
    question = state["question"]
    documents = state["documents"]
    try:
        web_results = str(web_search_tool().run(question))
    except Exception as e:
        web_results = f"Web search failed or timed out ({e})."
        
    web_results = Document(page_content=web_results, metadata={"source": "Web Search"})
    documents.append(web_results)
    return {"documents": documents, "question": question}
