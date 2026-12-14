from library_app.models import Book, LibraryData, User


class LibraryError(Exception):
    """A library rule was broken, for example a book that is already borrowed."""


class Library:
    def __init__(self, data: LibraryData) -> None:
        self.data = data

    def add_book(self, book: Book) -> None:
        if any(b.isbn == book.isbn for b in self.data.books):
            raise LibraryError(f"A book with ISBN {book.isbn} already exists")
        self.data.books.append(book)

    def add_user(self, user: User) -> None:
        if any(u.user_id == user.user_id for u in self.data.users):
            raise LibraryError(f"A user with ID {user.user_id} already exists")
        self.data.users.append(user)

    def find_book(self, isbn: str) -> Book:
        isbn = isbn.strip()
        for book in self.data.books:
            if book.isbn == isbn:
                return book
        raise LibraryError(f"No book with ISBN {isbn}")

    def find_user(self, user_id: str) -> User:
        user_id = user_id.strip()
        for user in self.data.users:
            if user.user_id == user_id:
                return user
        raise LibraryError(f"No user with ID {user_id}")

    def borrow_book(self, user_id: str, isbn: str) -> Book:
        user = self.find_user(user_id)
        book = self.find_book(isbn)

        # Check every rule first, and change state only after all checks pass.
        if not book.is_available:
            raise LibraryError(f"'{book.title}' is already borrowed")
        if len(user.borrowed_isbns) >= User.MAX_BOOKS:
            raise LibraryError(
                f"{user.name} already borrowed {User.MAX_BOOKS} books"
            )

        book.is_available = False
        user.borrowed_isbns.append(book.isbn)
        return book

    def return_book(self, user_id: str, isbn: str) -> Book:
        user = self.find_user(user_id)
        book = self.find_book(isbn)

        if book.isbn not in user.borrowed_isbns:
            raise LibraryError(f"{user.name} did not borrow '{book.title}'")

        user.borrowed_isbns.remove(book.isbn)
        book.is_available = True
        return book

    def list_available_books(self) -> list[Book]:
        return [book for book in self.data.books if book.is_available]

    def search_books(self, keyword: str) -> list[Book]:
        keyword = keyword.strip().lower()
        return [
            book
            for book in self.data.books
            if keyword in book.title.lower() or keyword in book.author.lower()
        ]