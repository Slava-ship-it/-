from datetime import datetime

class Book:
    """Модель книги с валидацией данных через свойства."""
    
    def __init__(self, title: str, author: str, genre: str, pages: int):
        self.title = title
        self.author = author
        self.genre = genre
        self.pages = pages

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str):
        if not value or not value.strip():
            raise ValueError("Название книги не может быть пустым.")
        self._title = value.strip()

    @property
    def author(self) -> str:
        return self._author

    @author.setter
    def author(self, value: str):
        if not value or not value.strip():
            raise ValueError("Имя автора не может быть пустым.")
        self._author = value.strip()

    @property
    def genre(self) -> str:
        return self._genre

    @genre.setter
    def genre(self, value: str):
        if not value or not value.strip():
            raise ValueError("Жанр не может быть пустым.")
        self._genre = value.strip()

    @property
    def pages(self) -> int:
        return self._pages

    @pages.setter
    def pages(self, value: int):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Количество страниц должно быть целым числом больше нуля.")
        self._pages = value

    def to_dict(self) -> dict:
        """Преобразование объекта в словарь для JSON."""
        return {
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "pages": self.pages
        }

    def __str__(self) -> str:
        return f'"{self.title}" — {self.author} (Жанр: {self.genre}, Страниц: {self.pages})'


class ActionHistory:
    """Класс для хранения истории действий на основе структуры Стек."""
    
    def __init__(self):
        self._history = []

    def push_action(self, action: str):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self._history.append(f"[{timestamp}] {action}")

    def get_history(self) -> list:
        return list(reversed(self._history))