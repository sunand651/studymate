from transformers import pipeline
import re

class QAEngine:
    def __init__(self, context):
        self.context = context
        self.qa_pipeline = pipeline("question-answering", model="distilbert-base-uncased-distilled-squad")

    def answer_question(self, question):
        result = self.qa_pipeline({
            "context": self.context,
            "question": question
        })

        # Extract surrounding context for more complete answer
        answer_start = result["start"]
        answer_end = result["end"]

        # Expand window around answer
        window = 300  # characters before and after
        snippet = self.context[max(0, answer_start - window):min(len(self.context), answer_end + window)]

        # Find the nearest sentence boundaries
        sentences = re.split(r'(?<=[.?!])\s+', snippet)
        answer_sentence = next((s for s in sentences if result["answer"] in s), result["answer"])

        return f"Answer: {result['answer']}\n\nFull Sentence: {answer_sentence}"
