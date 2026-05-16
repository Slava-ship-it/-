from models import Book

class ConsoleView:
    def show_menu(self):
        print("\n=== BOOK TRACKER MENU ===")
        print("1. Показать все книги")
        print("2. Добавить книгу")
        print("3. Редактировать книгу")
        print("4. Удалить книгу")
        print("5. Фильтрация книг")
        print("6. Показать историю действий")
        print("0. Выход")

    def display_books(self, books: list[Book]):
        print("\n--- Список книг ---")
        if not books:
            print("Список пуст.")
            return
        for index, book in enumerate(books, start=1):
            print(f"{index}. {book}")

    def prompt_input(self, message: str) -> str:
        return input(message)

    def show_message(self, message: str, is_error: bool = False):
        if is_error:
            print(f"\033[91mОшибка: {message}\033[0m")  # Красный текст
        else:
            print(f"\033[92m{message}\033[0m")  # Зеленый текст