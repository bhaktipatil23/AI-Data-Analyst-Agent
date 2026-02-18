import logging
import requests
from app.core.config import OLLAMA_BASE_URL, OLLAMA_MODEL

logger = logging.getLogger(__name__)

def generate_insight(data_table: list, chart_config: dict, user_query: str) -> str:
    logger.info(f"[INSIGHT AGENT] Generating insights for {len(data_table)} rows")
    
    prompt = f"""Analyze this data and provide insights.
User Query: {user_query}
Data: {data_table}
Chart Type: {chart_config.get('type', 'unknown')}

Provide a brief, actionable insight (2-3 sentences)."""
    
    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    
    insight = response.json()["response"]
    logger.info(f"[INSIGHT AGENT] Generated insight: {insight}")
    return insight
