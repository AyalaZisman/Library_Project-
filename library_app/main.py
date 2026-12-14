from pydantic import ValidationError

from library_app.library import Library, LibraryError
from library_app.models import Book, User
from library_app.storage import load_data, save_data

FILENAME = "library.json"

MENU = """
===== Library Menu =====
1. Add book
2. Add user
3. Borrow book
4. Return book
5. Show available books
6. Search books
7. Save and exit
========================"""


def add_book(library: Library) -> None:
    raw = {
        "isbn": input("ISBN (13 digits): "),
        "title": input("Title: "),
        "author": input("Author: "),
        "pages": input("Pages: "),
        "category": input("Category (fiction/science/history): "),
    }
    book = Book.model_validate(raw)
    library.add_book(book)
    print(f"Book added: {book}")


def add_user(library: Library) -> None:
    raw = {
        "user_id": input("User ID: "),
        "name": input("Name: "),
    }
    user = User.model_validate(raw)
    library.add_user(user)
    print(f"User added: {user.name} (ID: {user.user_id}) - borrowed: {user.borrowed_isbns}")


def borrow_book(library: Library) -> None:
    user_id = input("User ID: ")
    isbn = input("ISBN: ")
    book = library.borrow_book(user_id, isbn)
    print(f"Borrowed: {book.title}")


def return_book(library: Library) -> None:
    user_id = input("User ID: ")
    isbn = input("ISBN: ")
    book = library.return_book(user_id, isbn)
    print(f"Returned: {book.title}")


def show_available_books(library: Library) -> None:
    books = library.list_available_books()
    if not books:
        print("No available books.")
        return
    for book in books:
        print(book)


def search_books(library: Library) -> None:
    keyword = input("Title or author: ")
    books = library.search_books(keyword)
    if not books:
        print("No books found.")
        return
    for book in books:
        print(book)


ACTIONS = {
    "1": add_book,
    "2": add_user,
    "3": borrow_book,
    "4": return_book,
    "5": show_available_books,
    "6": search_books,
}


def main() -> None:
    try:
        data = load_data(FILENAME)
    except ValidationError as error:
        print(f"Could not load {FILENAME}:")
        print(error)
        return  # exit without saving, so the damaged file is not overwritten

    library = Library(data)

    while True:
        print(MENU)
        choice = input("Enter choice: ").strip()

        if choice == "7":
            save_data(library.data, FILENAME)
            print("Data saved. Goodbye!")
            break

        action = ACTIONS.get(choice)
        if action is None:
            print("Invalid choice, please enter a number from 1 to 7.")
            continue

        try:
            action(library)
        except ValidationError as error:
            print("Invalid input:")
            print(error)
        except LibraryError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()