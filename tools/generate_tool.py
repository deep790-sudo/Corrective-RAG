from models.LLM import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


def rag_chain():
    prompt = PromptTemplate(
    template="""You are an assistant for question-answering tasks.
        Use the following pieces of retrieved context to give a concise answer to the question.
        If you don't know the answer, just say that you don't know.
        
        Question: {question}
        Context: {context}
        Answer:""",
        input_variables=["question", "context"],
    )

    return prompt | llm | StrOutputParser()
