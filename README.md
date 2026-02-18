# AI Data Analyst Agent

An intelligent data analysis system that uses AI to convert natural language queries into SQL, execute them, and provide insights with visualizations.

## Architecture

- **Frontend:** React + Vite + Axios + Chart.js
- **Backend:** FastAPI + LangChain
- **Database:** MySQL
- **AI:** Ollama (Llama3) - FREE local LLM

## Features

- Natural language to SQL conversion
- Automatic data visualization (Bar, Line, Pie charts)
- AI-powered insights generation
- Real-time query execution
- Interactive dashboard with Excel-like tables
- **100% FREE** - No API costs (uses local Ollama)

## Setup Instructions

### Prerequisites

- Python 3.12+
- Node.js 18+
- MySQL 8.0+
- Ollama (for local AI)

### Ollama Setup

1. Install Ollama:
```bash
# Windows
winget install Ollama.Ollama

# Or download from: https://ollama.com/download
```

2. Pull Llama3 model:
```bash
ollama pull llama3
```

3. Verify installation:
```bash
ollama list
```

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file from template:
```bash
cp ../.env.example ../.env
```

4. Edit `.env` and add your credentials:
- Ollama settings (default: http://localhost:11434)
- MySQL database connection string

5. Run the backend:
```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the frontend:
```bash
npm run dev
```

### Database Setup

1. Create MySQL database:
```sql
CREATE DATABASE ai_data_agent_db;
```

2. Import your data or create sample tables

## Usage

1. Open browser at `http://localhost:3000`
2. Enter natural language query (e.g., "Show me revenue by country")
3. Click "Analyze"
4. View results with:
   - AI-generated insights
   - Interactive charts (Bar/Line/Pie)
   - Excel-like data table

## Workflow

1. **User Query** → Frontend captures input
2. **Intent Analysis** → Ollama/Llama3 understands query intent
3. **SQL Generation** → Ollama/Llama3 creates SQL query
4. **SQL Validation** → Validates syntax and security
5. **Database Execution** → Runs query on MySQL
6. **Visualization** → Creates chart configuration
7. **Insight Generation** → Ollama/Llama3 analyzes results
8. **Response** → Returns data, chart, and insights

## Technology Stack

**Backend:**
- FastAPI - REST API framework
- LangChain - Linear agent workflow orchestration
- Ollama - Local LLM inference
- SQLAlchemy - Database ORM

**Frontend:**
- React - UI framework
- Vite - Build tool
- Chart.js - Data visualization
- Axios - HTTP client

**AI:**
- Ollama - Local LLM server
- Llama3 - Language model (FREE)

## Benefits

- ✅ **FREE** - No API costs, runs locally
- ✅ **PRIVATE** - Data never leaves your machine
- ✅ **FAST** - No internet latency
- ✅ **UNLIMITED** - No rate limits or quotas

## Troubleshooting

### Ollama Connection Error
- Ensure Ollama is running: `ollama list`
- Check OLLAMA_BASE_URL in .env (default: http://localhost:11434)

### MySQL Connection Error
- Check username, password, host, and port in DATABASE_URL
- Ensure MySQL server is running

### Charts Not Showing
- Check browser console (F12) for errors
- Ensure data has numeric values for Y-axis

## License

MIT License
