from typing import TypedDict, List, Dict, Any

class AgentState(TypedDict):
    user_query: str
    schema_json: str
    intent: str
    sql_query: str
    data_table: List[Dict[str, Any]]
    chart_config: Dict[str, Any]
    insight: str
