# AI Data Analyst Agent - Data Flow Architecture

## Complete Data Processing Flow

### 1. FRONTEND → BACKEND (Request Flow)

```
User Input (Dashboard.jsx)
    ↓
QueryInput Component (user types query)
    ↓
apiClient.js (axios POST request)
    ↓
http://localhost:8000/api/query
```

**Files Involved:**
- `frontend/src/pages/Dashboard.jsx` - User interface
- `frontend/src/components/QueryInput.jsx` - Input form
- `frontend/src/api/apiClient.js` - HTTP client (connects to backend)

---

### 2. BACKEND ENTRY POINT

```
FastAPI Server (main.py)
    ↓
CORS Middleware (allows frontend access)
    ↓
API Router (/api prefix)
    ↓
routes.py → run_query() endpoint
```

**Files Involved:**
- `backend/app/main.py` - FastAPI app initialization
- `backend/app/api/routes.py` - API endpoint handler

**What Happens:**
- Receives POST request with `{user_input: "What are the categories"}`
- Validates request using Pydantic schema
- Logs the incoming request

---

### 3. WORKFLOW ORCHESTRATION (LangGraph)

```
routes.py calls run_workflow()
    ↓
graph_builder.py (Workflow Orchestrator)
    ↓
Executes 6 Sequential Steps (Nodes)
```

**File:** `backend/app/langgraph_workflow/graph_builder.py`

**LangGraph Role:**
- LangGraph is a framework for building stateful, multi-step workflows
- Each step is a "node" that processes data and passes to next node
- Currently implemented as sequential function calls (can be upgraded to StateGraph)

---

### 4. STEP-BY-STEP NODE EXECUTION

#### **STEP 1: Intent Agent (LLM-Powered)**
```
File: backend/app/langgraph_workflow/nodes/intent_agent.py

Input: User query + Database schema
Process: 
  - Calls  Gemini flash 2.5 flash
  - Analyzes what user wants
  - Determines query intent
Output: Intent description (e.g., "User wants to retrieve all categories")
```

**LangChain/OpenAI Integration:**
- Uses Gemini Python SDK
- Sends prompt toGemini flash 2.5 flash
- Gets natural language understanding of query

---

#### **STEP 2: SQL Generator (LLM-Powered)**
```
File: backend/app/langgraph_workflow/nodes/sql_generator.py

Input: Intent + Database schema
Process:
  - Calls Gemini flash 2.5 flash
  - Converts intent to SQL query
  - Uses schema to ensure valid table/column names
Output: SQL query (e.g., "SELECT DISTINCT category FROM products")
```

**LangChain/OpenAI Integration:**
- Uses Gemini to generate SQL from natural language
- Schema-aware generation

---

#### **STEP 3: SQL Validator**
```
File: backend/app/langgraph_workflow/nodes/sql_validator.py

Input: Generated SQL query
Process:
  - Validates SQL syntax
  - Checks for security issues (SQL injection)
  - Ensures query is safe to execute
Output: Validated SQL query
```

**No LLM:** Pure Python validation logic

---

#### **STEP 4: Database Execution**
```
File: backend/app/services/data_processing.py

Input: Validated SQL query
Process:
  - Connects to MySQL database using SQLAlchemy
  - Executes SQL query
  - Fetches results
Output: List of dictionaries (rows from database)
  Example: [{"category": "Electronics"}, {"category": "Clothing"}]
```

**Database Connection:**
- Uses SQLAlchemy ORM
- Connects via DATABASE_URL from .env
- Returns raw data from MySQL

---

#### **STEP 5: Visualization Formatter**
```
File: backend/app/services/visualization_formatter.py

Input: Data rows from database
Process:
  - Analyzes data structure
  - Determines best chart type (bar, line, pie, table)
  - Creates chart configuration
Output: Chart config object
  Example: {"type": "bar", "x": "category", "y": "count"}
```

**No LLM:** Rule-based logic for chart selection

---

#### **STEP 6: Insight Agent (LLM-Powered)**
```
File: backend/app/langgraph_workflow/nodes/insight_agent.py

Input: Data + Chart config + Original query
Process:
  - Calls OpenAI GPT-4o-mini
  - Analyzes data patterns
  - Generates human-readable insights
Output: Insight text (e.g., "Found 5 categories, Electronics has highest sales")
```

**LangChain/OpenAI Integration:**
- Uses OpenAI for data analysis
- Generates business insights

---

### 5. RESPONSE ASSEMBLY

```
graph_builder.py combines all results:
{
  "data_table": [...],      // From Step 4
  "chart_config": {...},    // From Step 5
  "insight": "..."          // From Step 6
}
    ↓
routes.py validates response schema
    ↓
FastAPI sends JSON response
```

---

### 6. BACKEND → FRONTEND (Response Flow)

```
FastAPI Response
    ↓
apiClient.js receives response
    ↓
Dashboard.jsx updates state
    ↓
Components render:
  - DataTable.jsx (shows data_table)
  - ChartView.jsx (shows chart_config)
  - InsightCard.jsx (shows insight)
```

---

## LangGraph vs LangChain

### **Current Implementation:**
- **LangGraph:** Used for workflow orchestration (sequential node execution)
- **LangChain:** Not directly used (could be added for advanced features)
- **OpenAI SDK:** Direct API calls to GPT-4o-mini

### **LangGraph Features Used:**
1. **State Management:** AgentState tracks data between nodes
2. **Node Execution:** Each step is a node in the graph
3. **Sequential Flow:** Nodes execute in order

### **Potential LangChain Integration:**
- **Chains:** Could replace individual OpenAI calls
- **Agents:** Could add autonomous decision-making
- **Memory:** Could add conversation history
- **Tools:** Could add external API integrations

---

## Data Flow Summary

```
User Query
    ↓
[Frontend] React Dashboard
    ↓
[HTTP] Axios POST /api/query
    ↓
[Backend] FastAPI routes.py
    ↓
[Orchestrator] graph_builder.py (LangGraph)
    ↓
[Node 1] intent_agent.py → OpenAI (understand query)
    ↓
[Node 2] sql_generator.py → OpenAI (generate SQL)
    ↓
[Node 3] sql_validator.py → Validate SQL
    ↓
[Node 4] data_processing.py → MySQL Database
    ↓
[Node 5] visualization_formatter.py → Chart config
    ↓
[Node 6] insight_agent.py → OpenAI (generate insights)
    ↓
[Response] JSON {data_table, chart_config, insight}
    ↓
[Frontend] React Components render results
```

---

## Key Technologies

1. **FastAPI:** REST API framework
2. **LangGraph:** Workflow orchestration
3. **Gemini flash 2.5 flash**:Natural language processing
4. **SQLAlchemy:** Database ORM
5. **MySQL:** Data storage
6. **React:** Frontend UI
7. **Axios:** HTTP client

---

## Configuration Files

- `.env` - Environment variables (API keys, DB connection)
- `config.py` - Loads environment variables
- `logging_config.py` - Logging setup

---

## Current Limitations

1. **Mock Data:** Currently returns hardcoded data (needs valid OpenAI API key)
2. **No LangChain:** Direct OpenAI calls (could use LangChain for advanced features)
3. **Simple Validation:** Basic SQL validation (could add more security checks)
4. **No Caching:** Every query hits OpenAI (could add caching)
5. **No Error Recovery:** If one node fails, entire workflow fails

---

## Next Steps to Make It Fully Functional

1. **Add valid OpenAI API key** with credits
2. **Connect to real MySQL database** with actual data
3. **Implement schema_reader.py** to read real database schema
4. **Add error handling** for each node
5. **Implement LangGraph StateGraph** for better state management
6. **Add LangChain** for advanced features (memory, tools, agents)
