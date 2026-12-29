from itertools import chain as iter_chain
from tools.generate_tool import rag_chain


def generate(state):
    question = state["question"]
    documents = state["documents"]

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = rag_chain()
    generation = chain.stream({"context": format_docs(documents), "question": question})

    has_web = any(doc.metadata.get("source") == "Web Search" for doc in documents)
    has_local = any(doc.metadata.get("source") != "Web Search" for doc in documents)

    if has_web and not has_local:
        notice = (
            "**Note:** No relevant information was found in the uploaded document. "
            "Falling back to web search:\n\n"
        )
        generation = iter_chain([notice], generation)
    elif has_web and has_local:
        notice = (
            "**Note:** Partial match found in the uploaded document. "
            "Supplementing with web search:\n\n"
        )
        generation = iter_chain([notice], generation)

    return {"context": documents, "question": question, "generation": generation}
