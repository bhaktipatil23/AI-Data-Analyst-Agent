import logging
import requests
import re
from app.core.config import OLLAMA_BASE_URL, OLLAMA_MODEL

logger = logging.getLogger(__name__)

def generate_sql(intent: str, schema_json: str) -> str:
    logger.info(f"[SQL GENERATOR] Generating SQL for intent")
    
    prompt = f"""Generate a SQL query based on this intent and schema.
Schema: {schema_json}
Intent: {intent}

IMPORTANT: 
- Wrap table names in backticks (`) if they contain special characters like hyphens.
- Return ONLY the SQL query without any markdown formatting or code blocks.
- Do not include ``` or any other formatting."""
    
    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    
    sql = response.json()["response"].strip()
    
    # Remove markdown code blocks
    sql = re.sub(r'^```\w*\n?', '', sql)
    sql = re.sub(r'\n?```$', '', sql)
    sql = sql.strip()
    
    # Auto-fix: Add backticks to table names with hyphens
    if '-' in sql and '`' not in sql:
        sql = re.sub(r'FROM\s+([\w-]+)', r'FROM `\1`', sql)
        sql = re.sub(r'JOIN\s+([\w-]+)', r'JOIN `\1`', sql)
    
    logger.info(f"[SQL GENERATOR] Generated SQL: {sql}")
    return sql
