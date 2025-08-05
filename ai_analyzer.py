from transformers import pipeline
import spacy

class AIAnalyzer:
    def __init__(self):
        self.summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
        self.sentiment_analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
        self.nlp = spacy.load("en_core_web_sm")

    def summarize(self, text):
        summary = self.summarizer(text, max_length=50, min_length=20, do_sample=False)[0]['summary_text']
        return summary

    def extract_keywords(self, text):
        doc = self.nlp(text)
        keywords = [chunk.text for chunk in doc.noun_chunks if len(chunk.text.split()) > 1]
        return keywords

    def analyze_sentiment(self, text):
        result = self.sentiment_analyzer(text[:512])[0]
        return result['label'], result['score']