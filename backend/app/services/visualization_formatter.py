import logging

logger = logging.getLogger(__name__)

def format_chart(data: list) -> dict:
    logger.info(f"[VISUALIZATION] Formatting chart for {len(data)} rows")
    
    if not data:
        return {"type": "none"}
    
    columns = list(data[0].keys())
    
    # Simple logic: if 2 columns, use bar chart
    if len(columns) == 2:
        chart_config = {
            "type": "bar",
            "x": columns[0],
            "y": columns[1]
        }
    else:
        chart_config = {
            "type": "table",
            "columns": columns
        }
    
    logger.info(f"[VISUALIZATION] Chart config: {chart_config}")
    return chart_config
