from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.langchain_workflow.llm import llm
import re
import logging

logger = logging.getLogger(__name__)

def generate_sql(intent: str, schema_json: str) -> str:

    prompt = ChatPromptTemplate.from_template("""
    Generate a SQL query.

    Schema:
    {schema}

    Intent:
    {intent}

    Rules:
    - Return ONLY raw SQL
    - No markdown
    - No explanation
    - Wrap table names with hyphens in backticks
    """)

    chain = prompt | llm | StrOutputParser()

    sql = chain.invoke({
        "schema": schema_json,
        "intent": intent
    }).strip()
    
    logger.info(f"[SQL GENERATOR] Raw SQL from LLM: {sql}")
    
    # Remove markdown code blocks if present
    sql = re.sub(r'^```\w*\n?', '', sql)
    sql = re.sub(r'\n?```$', '', sql)
    sql = sql.strip()
    
    logger.info(f"[SQL GENERATOR] After markdown removal: {sql}")
    
    # Auto-fix: Add backticks to table names with hyphens
    if '-' in sql and '`' not in sql:
        sql = re.sub(r'FROM\s+([\w-]+)', r'FROM `\1`', sql, flags=re.IGNORECASE)
        sql = re.sub(r'JOIN\s+([\w-]+)', r'JOIN `\1`', sql, flags=re.IGNORECASE)
        logger.info(f"[SQL GENERATOR] After backtick fix: {sql}")
    
    return sql