import json
import os
from models import Book

class JsonStorage:
    FILE_PATH = "books.json"

    @classmethod
    def save(cls, books: list[Book]):
        with open(cls.FILE_PATH, "w", encoding="utf-8") as f:
            data = [book.to_dict() for book in books]
            json.dump(data, f, ensure_ascii=False, indent=4)

    @classmethod
    def load(cls) -> list[Book]:
        if not os.path.exists(cls.FILE_PATH):
            return []
        try:
            with open(cls.FILE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [Book(b["title"], b["author"], b["genre"], int(b["pages"])) for b in data]
        except (json.JSONDecodeError, KeyError, ValueError):
            return []