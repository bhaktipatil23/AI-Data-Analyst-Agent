from pydantic import BaseModel
from typing import List, Dict, Any

class QueryResponse(BaseModel):
    data_table: List[Dict[str, Any]]
    chart_config: Dict[str, Any]
    insight: str
