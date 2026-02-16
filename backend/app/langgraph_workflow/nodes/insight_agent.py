import logging
from google import genai
from google.genai import types
from app.core.config import GEMINI_API_KEY

logger = logging.getLogger(__name__)
client = genai.Client(api_key=GEMINI_API_KEY)

def generate_insight(data_table: list, chart_config: dict, user_query: str) -> str:
    logger.info(f"[INSIGHT AGENT] Generating insights for {len(data_table)} rows")
    
    prompt = f"""Analyze this data and provide insights.
User Query: {user_query}
Data: {data_table}
Chart Type: {chart_config.get('type', 'unknown')}

Provide a brief, actionable insight (2-3 sentences)."""
    
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents=prompt
    )
    
    insight = response.text
    logger.info(f"[INSIGHT AGENT] Generated insight: {insight}")
    return insight
