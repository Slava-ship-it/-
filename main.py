from controllers import BookController
from views import ConsoleView

if __name__ == "__main__":
    view = ConsoleView()
    controller = BookController(view)
    controller.run()