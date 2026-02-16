import logging
from openai import OpenAI
from app.core.config import OPENAI_API_KEY

logger = logging.getLogger(__name__)
client = OpenAI(api_key=OPENAI_API_KEY)

def generate_insight(data_table: list, chart_config: dict, user_query: str) -> str:
    logger.info(f"[INSIGHT AGENT] Generating insights for {len(data_table)} rows")
    
    prompt = f"""Analyze this data and provide insights.
User Query: {user_query}
Data: {data_table}
Chart Type: {chart_config.get('type', 'unknown')}

Provide a brief, actionable insight (2-3 sentences)."""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    
    insight = response.choices[0].message.content
    logger.info(f"[INSIGHT AGENT] Generated insight: {insight}")
    return insight
