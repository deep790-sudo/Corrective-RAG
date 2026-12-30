from tools.transform_tool import question_rewriter


def transform_query(state):
    question = state["question"]
    better_question = question_rewriter().invoke({"question": question})
    return {"search_query": better_question}
