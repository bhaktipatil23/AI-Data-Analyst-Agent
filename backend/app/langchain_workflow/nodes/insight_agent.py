from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.langchain_workflow.llm import llm

def generate_insight(data_table: list, chart_config: dict, user_query: str) -> str:

    prompt = ChatPromptTemplate.from_template("""
    Analyze this data and provide insights.

    User Query:
    {query}

    Data:
    {data}

    Chart Type:
    {chart_type}

    Provide 2-3 concise actionable insights.
    """)

    chain = prompt | llm | StrOutputParser()

    return chain.invoke({
        "query": user_query,
        "data": data_table,
        "chart_type": chart_config.get("type", "unknown")
    })