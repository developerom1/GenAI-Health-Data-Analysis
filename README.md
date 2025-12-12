# GenAI Solution for Conducting Health Data Analysis

This project implements a Generative AI solution for analyzing health data from two datasets: Health Dataset 1 (patient demographics and health metrics) and Health Dataset 2 (daily physical activity).

## Features

- **Data Integration**: Temporarily joins data from multiple sources on the fly.
- **Query Generation**: Uses GPT-2 to generate SQL queries from natural language.
- **Insight Generation**: Provides natural language responses and recommendations.
- **Web Interface**: Streamlit-based UI for user interaction.
- **Evaluation**: Metrics for response quality using ROUGE and word overlap.

## Setup Instructions

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the Streamlit app:
   ```
   streamlit run src/app.py
   ```

## Project Structure

- `data/`: Contains sample datasets.
- `src/`: Source code modules.
  - `preprocess.py`: Data cleaning and preprocessing.
  - `database.py`: Data loading and querying.
  - `query_generator.py`: GenAI-based SQL query generation.
  - `response_generator.py`: Natural language response generation.
  - `evaluation.py`: Response quality metrics.
  - `app.py`: Streamlit web interface.

## Ethical Considerations

- Uses local models to avoid data leakage.
- No external API calls that could expose proprietary data.
- Hypothetical data used for demonstration.

## Design Decisions

- SQLite for in-memory data handling to enable temporary joins.
- GPT-2 for GenAI due to availability and ease of use.
- Streamlit for simple web interface.
- ROUGE and word overlap for evaluation metrics.
