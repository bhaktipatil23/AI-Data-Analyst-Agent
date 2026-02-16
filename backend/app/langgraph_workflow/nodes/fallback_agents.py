import logging
import re

logger = logging.getLogger(__name__)

def get_intent_fallback(user_query: str, schema_json: str) -> str:
    """Fallback intent analysis without OpenAI"""
    logger.info(f"[INTENT AGENT - FALLBACK] Analyzing query: {user_query}")
    
    query_lower = user_query.lower()
    
    if "categor" in query_lower:
        intent = "User wants to retrieve all categories from the database"
    elif "revenue" in query_lower or "sales" in query_lower:
        intent = "User wants to see revenue/sales data"
    elif "count" in query_lower or "how many" in query_lower:
        intent = "User wants to count records"
    else:
        intent = f"User wants to query data related to: {user_query}"
    
    logger.info(f"[INTENT AGENT - FALLBACK] Intent: {intent}")
    return intent

def generate_sql_fallback(intent: str, schema_json: str, user_query: str) -> str:
    """Fallback SQL generation without OpenAI"""
    logger.info(f"[SQL GENERATOR - FALLBACK] Generating SQL")
    
    query_lower = user_query.lower()
    
    # Simple pattern matching for common queries
    if "categor" in query_lower:
        sql = "SELECT DISTINCT category FROM products"
    elif "revenue" in query_lower:
        sql = "SELECT month, revenue FROM sales ORDER BY month"
    elif "product" in query_lower:
        sql = "SELECT * FROM products LIMIT 10"
    else:
        sql = "SELECT * FROM sales LIMIT 10"
    
    logger.info(f"[SQL GENERATOR - FALLBACK] Generated SQL: {sql}")
    return sql

def generate_insight_fallback(data_table: list, chart_config: dict, user_query: str) -> str:
    """Fallback insight generation without OpenAI"""
    logger.info(f"[INSIGHT AGENT - FALLBACK] Generating insights")
    
    if not data_table:
        return "No data found for your query."
    
    row_count = len(data_table)
    columns = list(data_table[0].keys()) if data_table else []
    
    insight = f"Found {row_count} records with {len(columns)} columns. "
    
    if row_count > 0:
        insight += f"Data includes: {', '.join(columns[:3])}."
    
    logger.info(f"[INSIGHT AGENT - FALLBACK] Generated insight: {insight}")
    return insight
