import json
from journal_entry import JournalEntry

class Journal:
    def __init__(self, file_path="journal_entries.json"):
        self.entries = []
        self.file_path = file_path
        self.load_entries()

    def add_entry(self, entry: JournalEntry):
        self.entries.append(entry)
        self.save_entries()

    def get_entries(self):
        return list(self.entries)

    def save_entries(self):
        with open(self.file_path, "w") as f:
            json.dump([e.to_dict() for e in self.entries], f, default=str)

    def load_entries(self):
        try:
            with open(self.file_path, "r") as f:
                entries_data = json.load(f)
                self.entries = [
                    JournalEntry(
                        text=ed.get("text", ""),
                        summary=ed.get("summary", ""),
                        keywords=ed.get("keywords", []),
                        sentiment_label=ed.get("sentiment_label", ""),
                        sentiment_score=ed.get("sentiment_score", 0.0),
                        created_at=ed.get("created_at", None)
                    )
                    for ed in entries_data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.entries = []