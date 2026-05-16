from models import Book, ActionHistory
from storage import JsonStorage
from views import ConsoleView

class BookController:
    def __init__(self, view: ConsoleView):
        self._view = view
        self._books = JsonStorage.load()
        self._history = ActionHistory()

    def run(self):
        while True:
            self._view.show_menu()
            choice = self._view.prompt_input("Выберите действие: ")
            if choice == "1": self.list_books()
            elif choice == "2": self.add_book()
            elif choice == "3": self.edit_book()
            elif choice == "4": self.delete_book()
            elif choice == "5": self.filter_books()
            elif choice == "6": self.show_history()
            elif choice == "0": break
            else: self._view.show_message("Неверный пункт меню.", is_error=True)

    def list_books(self):
        self._view.display_books(self._books)

    def add_book(self):
        try:
            t = self._view.prompt_input("Название: ")
            a = self._view.prompt_input("Автор: ")
            g = self._view.prompt_input("Жанр: ")
            p = int(self._view.prompt_input("Страницы: "))
            book = Book(t, a, g, p)
            self._books.append(book)
            JsonStorage.save(self._books)
            self._history.push_action(f"Добавлена книга: {t}")
            self._view.show_message("Книга успешно добавлена!")
        except ValueError as e:
            self._view.show_message(str(e), is_error=True)

    def edit_book(self):
        self.list_books()
        if not self._books: return
        try:
            idx = int(self._view.prompt_input("Номер книги для редактирования: ")) - 1
            if 0 <= idx < len(self._books):
                b = self._books[idx]
                old = b.title
                t = self._view.prompt_input(f"Новое название ({b.title}): ") or b.title
                a = self._view.prompt_input(f"Новый автор ({b.author}): ") or b.author
                g = self._view.prompt_input(f"Новый жанр ({b.genre}): ") or b.genre
                p_str = self._view.prompt_input(f"Новые страницы ({b.pages}): ")
                p = int(p_str) if p_str else b.pages
                
                b.title, b.author, b.genre, b.pages = t, a, g, p
                JsonStorage.save(self._books)
                self._history.push_action(f"Изменена книга: {old} -> {b.title}")
                self._view.show_message("Книга обновлена!")
            else:
                self._view.show_message("Неверный номер.", is_error=True)
        except ValueError as e:
            self._view.show_message(str(e), is_error=True)

    def delete_book(self):
        self.list_books()
        if not self._books: return
        try:
            idx = int(self._view.prompt_input("Номер книги для удаления: ")) - 1
            if 0 <= idx < len(self._books):
                removed = self._books.pop(idx)
                JsonStorage.save(self._books)
                self._history.push_action(f"Удалена книга: {removed.title}")
                self._view.show_message("Книга удалена.")
            else:
                self._view.show_message("Неверный номер.", is_error=True)
        except ValueError:
            self._view.show_message("Введите число.", is_error=True)

    def filter_books(self):
        print("\n1. По жанру\n2. По страницам (макс количество)")
        c = self._view.prompt_input("Выбор: ")
        if c == "1":
            g = self._view.prompt_input("Жанр: ").lower()
            res = [b for b in self._books if b.genre.lower() == g]
            self._view.display_books(res)
        elif c == "2":
            try:
                p = int(self._view.prompt_input("Макс страниц: "))
                res = [b for b in self._books if b.pages <= p]
                self._view.display_books(res)
            except ValueError:
                self._view.show_message("Неверное число.", is_error=True)

    def show_history(self):
        for record in self._history.get_history():
            print(record)