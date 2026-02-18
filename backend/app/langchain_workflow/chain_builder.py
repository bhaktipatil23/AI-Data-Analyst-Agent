import logging
from app.langchain_workflow.nodes.intent_agent import get_intent
from app.langchain_workflow.nodes.sql_generator import generate_sql
from app.langchain_workflow.nodes.sql_validator import validate_sql
from app.langchain_workflow.nodes.insight_agent import generate_insight
from app.services.data_processing import process_data
from app.services.visualization_formatter import format_chart

logger = logging.getLogger(__name__)

def run_workflow(user_query: str, schema_json: str):
    """Linear workflow using LangChain - Sequential agent execution"""
    logger.info("[WORKFLOW] Starting LangChain workflow execution")
    logger.info(f"[WORKFLOW] Input - User Query: {user_query}")
    logger.info(f"[WORKFLOW] Input - Schema: {schema_json}")
    
    # Step 1: Intent Analysis
    logger.info("[WORKFLOW] Step 1: Intent Analysis")
    intent = get_intent(user_query, schema_json)
    
    # Step 2: SQL Generation
    logger.info("[WORKFLOW] Step 2: SQL Generation")
    sql_query = generate_sql(intent, schema_json)
    
    # Step 3: SQL Validation
    logger.info("[WORKFLOW] Step 3: SQL Validation")
    validated_sql = validate_sql(sql_query, schema_json)
    
    # Step 4: Database Execution
    logger.info("[WORKFLOW] Step 4: Database Execution")
    data_table = process_data(validated_sql)
    
    # Step 5: Visualization
    logger.info("[WORKFLOW] Step 5: Visualization")
    chart_config = format_chart(data_table)
    
    # Step 6: Insight Generation
    logger.info("[WORKFLOW] Step 6: Insight Generation")
    insight = generate_insight(data_table, chart_config, user_query)
    
    result = {
        "data_table": data_table,
        "chart_config": chart_config,
        "insight": insight
    }
    
    logger.info(f"[WORKFLOW] Result - Data rows: {len(result['data_table'])}")
    logger.info(f"[WORKFLOW] Result - Chart type: {result['chart_config']['type']}")
    logger.info(f"[WORKFLOW] LangChain workflow completed successfully")
    
    return result
