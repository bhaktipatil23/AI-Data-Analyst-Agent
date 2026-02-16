import logging
from google import genai
from google.genai import types
from app.core.config import GEMINI_API_KEY

logger = logging.getLogger(__name__)
client = genai.Client(api_key=GEMINI_API_KEY)

def generate_sql(intent: str, schema_json: str) -> str:
    logger.info(f"[SQL GENERATOR] Generating SQL for intent")
    
    prompt = f"""Generate a SQL query based on this intent and schema.
Schema: {schema_json}
Intent: {intent}

Return ONLY the SQL query, nothing else."""
    
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents=prompt
    )
    
    sql = response.text.strip()
    logger.info(f"[SQL GENERATOR] Generated SQL: {sql}")
    return sql
