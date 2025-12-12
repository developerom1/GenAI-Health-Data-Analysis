def generate_sql_query(user_query):
    """Generate SQL query from natural language query using keyword matching."""
    query_lower = user_query.lower()

    if "average bmi" in query_lower and "high blood pressure" in query_lower:
        sql = "SELECT AVG(BMI) as average_bmi FROM health_dataset1 WHERE Blood_Pressure_Abnormality = 1"
    elif "average physical activity" in query_lower:
        sql = "SELECT AVG(Physical_activity) as average_steps FROM health_dataset2"
    elif "patients with smoking" in query_lower:
        sql = "SELECT COUNT(*) as count FROM health_dataset1 WHERE Smoking = 1"
    elif "chronic kidney disease" in query_lower:
        sql = "SELECT COUNT(*) as count FROM health_dataset1 WHERE Chronic_kidney_disease = 1"
    else:
        sql = "SELECT * FROM health_dataset1 LIMIT 10"  # Default query

    return sql

# Test the function
if __name__ == "__main__":
    query = "What is the average BMI for patients with high blood pressure?"
    sql = generate_sql_query(query)
    print("Generated SQL:", sql)
