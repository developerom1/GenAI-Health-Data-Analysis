import nltk
from rouge_score import rouge_scorer

def evaluate_response(generated_response, reference_response):
    """Evaluate the quality of generated response using BLEU and ROUGE scores."""
    # Simple word overlap score
    generated_words = set(generated_response.lower().split())
    reference_words = set(reference_response.lower().split())
    overlap = len(generated_words.intersection(reference_words)) / len(reference_words) if reference_words else 0

    # ROUGE score
    scorer = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)
    rouge_scores = scorer.score(reference_response, generated_response)

    return {
        'Word_Overlap': overlap,
        'ROUGE-1': rouge_scores['rouge1'].fmeasure,
        'ROUGE-2': rouge_scores['rouge2'].fmeasure,
        'ROUGE-L': rouge_scores['rougeL'].fmeasure
    }

# Test the function
if __name__ == "__main__":
    generated = "The average BMI for patients with high blood pressure is 28.5."
    reference = "Patients with high blood pressure have an average BMI of 28.5."
    scores = evaluate_response(generated, reference)
    print("Evaluation Scores:", scores)
