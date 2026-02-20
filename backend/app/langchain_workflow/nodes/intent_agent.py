from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.langchain_workflow.llm import llm

def get_intent(user_query: str, schema_json: str) -> str:

    prompt = ChatPromptTemplate.from_template("""
    Analyze this user query and determine the intent.

    Schema:
    {schema}

    User Query:
    {query}

    Return a clear description of the user's intent.
    """)

    chain = prompt | llm | StrOutputParser()

    return chain.invoke({
        "schema": schema_json,
        "query": user_query
    })