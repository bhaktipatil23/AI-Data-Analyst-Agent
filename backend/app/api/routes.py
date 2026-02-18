from fastapi import APIRouter, HTTPException
from app.schemas.request_schema import QueryRequest
from app.schemas.response_schema import QueryResponse
from app.langgraph_workflow.graph_builder import run_workflow
from app.database.schema_reader import get_schema
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/query", response_model=QueryResponse)
def run_query(request: QueryRequest):
    logger.info(f"=== NEW QUERY REQUEST ===")
    logger.info(f"User Input: {request.user_input}")
    
    try:
        # Fetch schema from database
        schema_json = get_schema()
        logger.info(f"Schema JSON: {schema_json}")
        
        logger.info("Starting workflow execution...")
        workflow_result = run_workflow(
            user_query=request.user_input,
            schema_json=schema_json
        )
        
        logger.info(f"Workflow completed successfully")
        logger.info(f"Data Table: {workflow_result['data_table']}")
        logger.info(f"Chart Config: {workflow_result['chart_config']}")
        logger.info(f"Insight: {workflow_result['insight']}")
        logger.info(f"=== REQUEST COMPLETED ===")
        
        return workflow_result
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))
