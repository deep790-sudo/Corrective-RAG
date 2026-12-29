from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from models.LLM import llm


def retrieval_grader():
    prompt = PromptTemplate(
            template="""You are a grader assessing relevance of a retrieved document to a user question.
    Here is the retrieved document:

    {document}

    Here is the user question: {question}
    If the document contains keywords related to the user question, grade it as relevant.
    It does not need to be a stringent test. The goal is to filter out erroneous retrievals.
    Give a binary 'yes' or 'no' score to indicate whether the document is relevant to the question.
    Provide the binary score as a JSON with a single key 'score' and no preamble or explanation.""",
        input_variables=["question", "document"],
    )
    return prompt | llm | JsonOutputParser()
