import logging
from openai import OpenAI
from app.core.config import OPENAI_API_KEY

logger = logging.getLogger(__name__)
client = OpenAI(api_key=OPENAI_API_KEY)

def generate_sql(intent: str, schema_json: str) -> str:
    logger.info(f"[SQL GENERATOR] Generating SQL for intent")
    
    prompt = f"""Generate a SQL query based on this intent and schema.
Schema: {schema_json}
Intent: {intent}

Return ONLY the SQL query, nothing else."""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    
    sql = response.choices[0].message.content.strip()
    logger.info(f"[SQL GENERATOR] Generated SQL: {sql}")
    return sql
