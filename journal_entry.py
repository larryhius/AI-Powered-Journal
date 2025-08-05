from datetime import datetime

class JournalEntry:
    def __init__(self, text, summary, keywords, sentiment_label, sentiment_score, created_at=None):
        self.text = text
        self.summary = summary
        self.keywords = keywords
        self.sentiment_label = sentiment_label
        self.sentiment_score = sentiment_score
        self.created_at = datetime.fromisoformat(created_at) if isinstance(created_at, str) else (created_at or datetime.now())

    def to_dict(self):
        return {
            "text": self.text,
            "summary": self.summary,
            "keywords": self.keywords,
            "sentiment_label": self.sentiment_label,
            "sentiment_score": self.sentiment_score,
            "created_at": self.created_at.isoformat(),
        }