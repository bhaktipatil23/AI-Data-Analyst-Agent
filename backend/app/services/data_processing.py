import logging
from sqlalchemy import create_engine, text
from app.core.config import DATABASE_URL

logger = logging.getLogger(__name__)

def process_data(sql: str) -> list:
    logger.info(f"[DATA PROCESSING] Executing SQL: {sql}")
    
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        result = conn.execute(text(sql))
        rows = [dict(row._mapping) for row in result]
        logger.info(f"[DATA PROCESSING] Retrieved {len(rows)} rows")
        return rows
