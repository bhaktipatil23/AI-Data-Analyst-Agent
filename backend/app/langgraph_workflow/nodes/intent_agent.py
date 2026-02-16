import logging
from google import genai
from google.genai import types
from app.core.config import GEMINI_API_KEY

logger = logging.getLogger(__name__)
client = genai.Client(api_key=GEMINI_API_KEY)

def get_intent(user_query: str, schema_json: str) -> str:
    logger.info(f"[INTENT AGENT] Analyzing query: {user_query}")
    
    prompt = f"""Analyze this user query and determine the intent.
Schema: {schema_json}
User Query: {user_query}

Return the intent and what data they want to retrieve."""
    
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents=prompt
    )
    
    intent = response.text
    logger.info(f"[INTENT AGENT] Intent: {intent}")
    return intent
