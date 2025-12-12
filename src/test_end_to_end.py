import sys
sys.path.append('.')

from query_generator import generate_sql_query
from database import execute_query
from response_generator import generate_insights
from evaluation import evaluate_response

def test_end_to_end():
    """Test the end-to-end pipeline."""
    user_query = "What is the average BMI for patients with high blood pressure?"

    # Step 1: Generate SQL query
    sql_query = generate_sql_query(user_query)
    print("Generated SQL Query:", sql_query)

    # Step 2: Execute query
    data = execute_query(sql_query)
    print("Fetched Data:", data)

    # Step 3: Generate insights
    insight = generate_insights(user_query, data)
    print("Generated Insight:", insight)

    # Step 4: Evaluate response
    reference = "The average BMI for patients with high blood pressure is approximately 28.5."
    scores = evaluate_response(insight, reference)
    print("Evaluation Scores:", scores)

if __name__ == "__main__":
    test_end_to_end()
