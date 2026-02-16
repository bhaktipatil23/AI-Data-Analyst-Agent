# backend/app/services/data_processing.py
import pandas as pd
from database.query_executor import execute_sql

def process_data(sql: str):
    df = execute_sql(sql)
    df['growth'] = df['revenue'].pct_change().fillna(0) * 100
    return df.to_dict(orient='records')
