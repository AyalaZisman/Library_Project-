# Library Management System

## Project Overview

This project is a command-line Library Management System developed in Python.

The system allows users to manage books and library members, borrow and return books, search for books, and save and load library data using a JSON file.

The project was developed as part of a Python programming course.

## Project Version

**Version 2 – Pydantic**

This version uses Pydantic for data modeling, validation, and data integrity.

## Team Members

- Ayala Brandman
- Bat Sheva Shachar

## Features

The system supports the following operations:

1. Add a new book.
2. Add a new library user.
3. Borrow a book.
4. Return a borrowed book.
5. Display all available books.
6. Search for books by title or author.
7. Save library data and exit the application.

### Data Validation

Pydantic is used to validate user input and library data.

Validation includes:

- ISBN must contain exactly 13 digits.
- Book title and author cannot be empty.
- Page count must be a positive integer.
- Book category must be one of: `fiction`, `science`, or `history`.
- User ID and name cannot be empty.
- Each user can borrow a maximum of 3 books.
- Duplicate books and users are not allowed.

Invalid inputs and failed operations are handled with appropriate error messages.

## Technologies Used

- Python
- Pydantic
- uv – Python project and dependency management
- JSON – Data storage
- Git and GitHub – Version control and collaboration

## Project Structure

```text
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
```

## Code Organization

The project is divided into four main modules, each with a specific responsibility:

- **models.py** – Defines the Book, User, and LibraryData models using Pydantic, including field validation and data constraints.
- **library.py** – Implements the library's business logic, including adding books and users, borrowing and returning books, searching, and checking availability.
- **storage.py** – Handles saving and loading library data using JSON serialization and Pydantic validation.
- **main.py** – Implements the command-line interface, displays the menu, receives user input, and connects the user to the library operations.

## Installation and Setup

### Prerequisites

- Python 3.13 or newer
- uv

### 1. Clone the Repository

```powershell
git clone https://github.com/AyalaZisman/Library_Project-.git
```

### 2. Navigate to the Project Directory

```powershell
cd Library_Project-
```

### 3. Install Dependencies

```powershell
uv sync
```

### 4. Run the Application

```powershell
uv run python -m library_app.main
```

## Usage

After running the application, the following menu will appear:

```text
===== Library Menu =====
1. Add book
2. Add user
3. Borrow book
4. Return book
5. Show available books
6. Search books
7. Save and exit
========================
```

Enter the number corresponding to the desired operation and follow the instructions.

## Data Storage

Library data is stored in a JSON file.

- Existing data is loaded when the application starts.
- Changes are saved when the user selects **Save and exit**.
- If the data file does not exist, the application starts with an empty library.
- Invalid or corrupted data is handled without unexpectedly overwriting the existing file.

## Division of Work

The project was developed collaboratively, with responsibilities divided as follows:

### Ayala Brandman
- **Task 1 – Data Models:** Implemented `models.py`, including the Book, User, and LibraryData models, Pydantic validation, field constraints, and data integrity.
- **Task 4 – User Interface:** Implemented `main.py`, including the command-line menu, user input handling, interaction with the library, and error handling.

### Bat Sheva Shachar
- **Task 2 – Library Logic:** Implemented `library.py`, including the library operations and business rules for managing books and users, borrowing, returning, and searching.
- **Task 3 – Data Storage:** Implemented `storage.py`, including saving and loading library data using JSON and Pydantic serialization and validation.

## GitHub Repository

[Library Management System – GitHub](https://github.com/AyalaZisman/Library_Project-.git)
