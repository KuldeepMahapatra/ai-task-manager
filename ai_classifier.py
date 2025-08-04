import openai
from transformers import pipeline

openai.api_key = "your-openai-api-key"

bert_classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
labels = ["Do First", "Schedule", "Delegate", "Eliminate"]

def classify_task(description):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a task manager that classifies tasks using the Eisenhower matrix."},
                {"role": "user", "content": f"Classify this task: {description}"}
            ],
            temperature=0.3
        )
        result = response['choices'][0]['message']['content']
        for label in labels:
            if label.lower() in result.lower():
                return label
        return "Schedule"
    except Exception:
        result = bert_classifier(description, labels)
        return result['labels'][0]
