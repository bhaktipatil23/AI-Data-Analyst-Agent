import logging

logger = logging.getLogger(__name__)

def validate_sql(sql: str, schema_json: str) -> str:
    logger.info(f"[SQL VALIDATOR] Validating SQL: {sql}")
    # Basic validation - check if SQL is not empty
    if not sql or len(sql.strip()) == 0:
        raise ValueError("Generated SQL is empty")
    logger.info("[SQL VALIDATOR] SQL validation passed")
    return sql
