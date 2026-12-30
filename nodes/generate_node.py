from itertools import chain as iter_chain
from tools.generate_tool import rag_chain


def generate(state):
    question = state["question"]
    documents = state.get("documents", [])

    generation = rag_chain().stream({"context": documents, "question": question})

    has_web = any(d.metadata.get("source") == "Web Search" for d in documents)
    has_local = any(d.metadata.get("source") != "Web Search" for d in documents)

    if has_web and not has_local:
        notice = (
            "**Note:** No relevant information was found in the uploaded document. "
            "Falling back to web search:\n\n"
        )
        generation = iter_chain([notice], generation)
    elif has_web and has_local:
        notice = (
            "**Note:** Supplementing uploaded document context with web search:\n\n"
        )
        generation = iter_chain([notice], generation)
    elif not documents:
        notice = (
            "**Note:** No relevant information was found in the uploaded document, "
            "and web search is currently unavailable.\n\n"
        )
        generation = iter_chain([notice], generation)

    return {"documents": documents, "question": question, "generation": generation}
    
