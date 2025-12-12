import streamlit as st
import sys
sys.path.append('.')

from query_generator import generate_sql_query
from database import create_database, execute_query
from response_generator import generate_insights
from evaluation import evaluate_response

# Create database connection
conn = create_database()

st.title("GenAI Health Data Analysis")

st.sidebar.header("Query Input")
user_query = st.sidebar.text_area("Enter your health data query:", "What is the average BMI for patients with high blood pressure?")

if st.sidebar.button("Analyze"):
    # Generate SQL query
    sql_query = generate_sql_query(user_query)
    st.write("Generated SQL Query:", sql_query)

    # Execute query
    data = execute_query(conn, sql_query)
    st.write("Fetched Data:", data.head() if not data.empty else "No data found")

    # Generate insights
    insight = generate_insights(user_query, data)
    st.write("Generated Insight:", insight)

    # Evaluate response (for demonstration)
    reference = "The average BMI for patients with high blood pressure is approximately 28.5."
    scores = evaluate_response(insight, reference)
    st.write("Evaluation Scores:", scores)

st.sidebar.markdown("---")
st.sidebar.markdown("**Ethical Note:** This system uses local models and hypothetical data to ensure privacy.")
