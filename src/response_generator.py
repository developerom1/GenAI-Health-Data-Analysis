from transformers import pipeline
from database import execute_query

# Load the GenAI model for response generation
response_pipeline = pipeline("text-generation", model="gpt2")

def generate_insights(query, data):
    """
    Generate natural language insights based on the query and fetched data.
    """
    # Prepare context from data
    context = f"Based on the health data analysis: {data.to_string() if not data.empty else 'No data available'}"

    # Generate response using GenAI
    prompt = f"User query: {query}\nContext: {context}\nProvide a helpful health insight:"
    response = response_pipeline(prompt, max_length=200, num_return_sequences=1)[0]['generated_text']

    return response

# Test the function
if __name__ == "__main__":
    # Example usage
    sample_data = {"average_bmi": 28.5, "count": 100}
    query = "What is the average BMI for patients with high blood pressure?"
    insight = generate_insights(query, sample_data)
    print("Generated Insight:", insight)
