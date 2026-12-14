Library Management System
A Python-based command-line application for managing a library. The system allows users to add books and members, borrow and return books, search for books, and save library data in a JSON file.
Project Overview
This project was developed as part of a Python programming course.
We chose Version 2 – Pydantic, which focuses on data validation, error handling, and separation of responsibilities between different modules.
The application uses Pydantic models to validate user input and JSON data, ensuring that invalid data does not enter the system.
Technologies
Python
Pydantic V2
uv – Python package and project manager
JSON – Data persistence
Git & GitHub – Version control
Features
Book Management: Add books with ISBN, title, author, number of pages, and category.
User Management: Add library users and track their borrowed books.
Borrow Books: Borrow available books while enforcing borrowing limits.
Return Books: Return borrowed books and update their availability.
Available Books: Display all currently available books.
Book Search: Search for books by title or author, regardless of letter case.
Data Validation: Validate input using Pydantic, including ISBN format, required text fields, positive page counts, and allowed book categories.
Error Handling: Handle validation errors and library rule violations without crashing the application.
JSON Persistence: Save and load library data, including book availability and borrowing information.
Project Structure
library_project/
│
├── library_app/
│   ├── __init__.py
│   ├── models.py
│   ├── library.py
│   ├── storage.py
│   └── main.py
│
├── pyproject.toml
├── uv.lock
├── README.md
└── library.json
Installation
Make sure Python and uv are installed.
Clone the repository:
git clone https://github.com/AyalaZisman/Library_Project-.git
Navigate to the project directory:
cd Library_Project-
Install project dependencies:
uv sync
Running the Application
Run the application from the project root directory:
uv run python -m library_app.main
Library Menu
===== Library Menu =====
1. Add book
2. Add user
3. Borrow book
4. Return book
5. Show available books
6. Search books
7. Save and exit
========================
Code Organization
The project is divided into separate modules, each responsible for a specific part of the application:
models.py – Defines the Book, User, and LibraryData Pydantic models, including field validation and data constraints.
library.py – Implements the Library class and manages business rules, including adding books and users, borrowing, returning, and searching.
storage.py – Handles loading and saving library data using JSON and Pydantic serialization.
main.py – Implements the command-line menu, handles user input, displays results, and manages exceptions.
Team Members & Work Distribution
The project was developed by:
Ayala Brandman – Implemented the Pydantic data models (models.py) and the command-line interface (main.py).
Bat Sheva Shachar– Implemented the library business logic (library.py) and data persistence (storage.py).


Both parts were integrated into a single Library Management System.
Data Storage
Library data is stored in a JSON file.
The application supports:
Loading existing library data when starting.
Initializing an empty library if the data file does not exist.
Validating loaded data using Pydantic.
Saving books, users, and borrowing information when exiting the application.
Version
Version 2 – Pydantic Implementation
This version emphasizes data validation, structured error handling, and separation between data models, business logic, storage, and user interface.
