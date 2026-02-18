import logging

logger = logging.getLogger(__name__)

def format_chart(data: list) -> dict:
    logger.info(f"[VISUALIZATION] Formatting chart for {len(data)} rows")
    
    if not data or len(data) == 0:
        return {"type": "none"}
    
    columns = list(data[0].keys())
    
    # Determine chart type based on data
    if len(columns) == 1:
        # Single column - pie chart for categories
        chart_config = {
            "type": "pie",
            "x": columns[0],
            "y": columns[0]
        }
    elif len(columns) == 2:
        # Two columns - check data type
        first_val = data[0][columns[1]]
        
        # If second column is numeric, use bar chart
        if isinstance(first_val, (int, float)) or (isinstance(first_val, str) and first_val.replace('.','',1).isdigit()):
            chart_config = {
                "type": "bar",
                "x": columns[0],
                "y": columns[1]
            }
        else:
            # Non-numeric, use pie chart
            chart_config = {
                "type": "pie",
                "x": columns[0],
                "y": columns[0]
            }
    else:
        # Multiple columns - use first two for bar chart
        chart_config = {
            "type": "bar",
            "x": columns[0],
            "y": columns[1] if len(columns) > 1 else columns[0]
        }
    
    logger.info(f"[VISUALIZATION] Chart config: {chart_config}")
    return chart_config
