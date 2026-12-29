from models.LLM import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


def question_rewriter():
    re_write_prompt = PromptTemplate(
    template="""You are a question re-writer that converts an input question to a better
    and simpler version that is optimized for web search.
    Look at the initial question and formulate an improved, clear search query.
    Here is the initial question:

    {question}

    Improved question with no preamble:""",
        input_variables=["question"],
    )
    return re_write_prompt | llm | StrOutputParser()
