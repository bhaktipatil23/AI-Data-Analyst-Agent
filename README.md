# AI Data Analyst Agent

An intelligent data analysis system that uses AI to convert natural language queries into SQL, execute them, and provide insights with visualizations.

## Architecture

- **Frontend:** React + Vite + Axios
- **Backend:** FastAPI + LangGraph + OpenAI
- **Database:** MySQL
- **AI:** GPT-4o-mini for intent analysis, SQL generation, and insights

## Features

- Natural language to SQL conversion
- Automatic data visualization
- AI-powered insights generation
- Real-time query execution
- Interactive dashboard

## Setup Instructions

### Prerequisites

- Python 3.12+
- Node.js 18+
- MySQL 8.0+
- OpenAI API key with credits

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
- OpenAI API key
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

3. Create `.env` file:
```bash
echo "VITE_BACKEND_URL=http://localhost:8000" > .env
```

4. Run the frontend:
```bash
npm run dev
```

### Database Setup

1. Create MySQL database:
```sql
CREATE DATABASE ai_data_agent_db;
```

2. Create sample tables (example):
```sql
CREATE TABLE products (
    id INT PRIMARY KEY,
    name VARCHAR(255),
    category VARCHAR(100),
    price DECIMAL(10,2)
);

CREATE TABLE sales (
    id INT PRIMARY KEY,
    month VARCHAR(50),
    revenue DECIMAL(10,2)
);
```

## Usage

1. Open browser at `http://localhost:3000`
2. Enter natural language query (e.g., "What are the categories?")
3. Click "Analyze"
4. View results, charts, and AI insights

## Project Structure

```
AI-Data-Analyst-Agent/
├── backend/
│   ├── app/
│   │   ├── api/              # API routes
│   │   ├── core/             # Configuration
│   │   ├── database/         # Database utilities
│   │   ├── langgraph_workflow/  # AI workflow
│   │   │   └── nodes/        # Workflow nodes
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic
│   │   └── main.py           # FastAPI app
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── api/              # API client
│   │   ├── components/       # React components
│   │   ├── pages/            # Page components
│   │   └── main.jsx          # Entry point
│   ├── package.json
│   └── vite.config.js
├── .env.example              # Environment template
├── .gitignore                # Git ignore rules
└── ARCHITECTURE.md           # Detailed architecture docs

## Workflow

1. **User Query** → Frontend captures input
2. **Intent Analysis** → AI understands what user wants
3. **SQL Generation** → AI creates SQL query
4. **SQL Validation** → Validates syntax and security
5. **Database Execution** → Runs query on MySQL
6. **Visualization** → Creates chart configuration
7. **Insight Generation** → AI analyzes results
8. **Response** → Returns data, chart, and insights

## Environment Variables

See `.env.example` for all required variables.

**Important:** Never commit `.env` file to Git!

## Troubleshooting

### OpenAI API Error 429
- Add credits to your OpenAI account at https://platform.openai.com/account/billing

### MySQL Connection Error
- Check username, password, host, and port in DATABASE_URL
- Ensure MySQL server is running

### CORS Error
- Verify FRONTEND_URL in backend .env matches your frontend URL

## Contributing

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## License

MIT License
