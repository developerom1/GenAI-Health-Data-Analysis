import pandas as pd
import sqlite3
from preprocess import load_datasets, preprocess_dataset1, preprocess_dataset2

def create_database():
    """Create an in-memory SQLite database and load preprocessed data."""
    conn = sqlite3.connect(':memory:')

    df1, df2 = load_datasets()
    df1_processed = preprocess_dataset1(df1)
    df2_processed = preprocess_dataset2(df2)

    df1_processed.to_sql('health_dataset1', conn, index=False, if_exists='replace')
    df2_processed.to_sql('health_dataset2', conn, index=False, if_exists='replace')

    return conn

def execute_query(conn, query):
    """Execute a SQL query on the database."""
    return pd.read_sql_query(query, conn)

def get_patient_data(conn, patient_id):
    """Get data for a specific patient by joining datasets."""
    query = f"""
    SELECT d1.*, AVG(d2.Physical_activity) as avg_physical_activity
    FROM health_dataset1 d1
    LEFT JOIN health_dataset2 d2 ON d1.Patient_Number = d2.Patient_Number
    WHERE d1.Patient_Number = {patient_id}
    GROUP BY d1.Patient_Number
    """
    return execute_query(conn, query)
