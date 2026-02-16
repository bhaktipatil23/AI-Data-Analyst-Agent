import logging
from sqlalchemy import create_engine, inspect
from app.core.config import DATABASE_URL
import json

logger = logging.getLogger(__name__)

def get_schema() -> str:
    logger.info("[SCHEMA READER] Reading database schema")
    
    try:
        engine = create_engine(DATABASE_URL)
        inspector = inspect(engine)
        
        schema = {"tables": []}
        
        for table_name in inspector.get_table_names():
            columns = [col['name'] for col in inspector.get_columns(table_name)]
            schema["tables"].append({
                "name": table_name,
                "columns": columns
            })
        
        schema_json = json.dumps(schema)
        logger.info(f"[SCHEMA READER] Schema: {schema_json}")
        return schema_json
    except Exception as e:
        logger.error(f"[SCHEMA READER] Error: {str(e)}")
        raise
