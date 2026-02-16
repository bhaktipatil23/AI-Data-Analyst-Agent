import logging
from openai import OpenAI
from app.core.config import OPENAI_API_KEY

logger = logging.getLogger(__name__)
client = OpenAI(api_key=OPENAI_API_KEY)

def get_intent(user_query: str, schema_json: str) -> str:
    logger.info(f"[INTENT AGENT] Analyzing query: {user_query}")
    
    prompt = f"""Analyze this user query and determine the intent.
Schema: {schema_json}
User Query: {user_query}

Return the intent and what data they want to retrieve."""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    
    intent = response.choices[0].message.content
    logger.info(f"[INTENT AGENT] Intent: {intent}")
    return intent
