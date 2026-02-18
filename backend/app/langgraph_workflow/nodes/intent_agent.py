import logging
import requests
from app.core.config import OLLAMA_BASE_URL, OLLAMA_MODEL

logger = logging.getLogger(__name__)

def get_intent(user_query: str, schema_json: str) -> str:
    logger.info(f"[INTENT AGENT] Analyzing query: {user_query}")
    
    prompt = f"""Analyze this user query and determine the intent.
Schema: {schema_json}
User Query: {user_query}

Return the intent and what data they want to retrieve."""
    
    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    
    intent = response.json()["response"]
    logger.info(f"[INTENT AGENT] Intent: {intent}")
    return intent
