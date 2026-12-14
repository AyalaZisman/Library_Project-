from pathlib import Path

from library_app.models import LibraryData


def load_data(filename: str) -> LibraryData:
    """Load the library from a JSON file.

    A missing file means a new, empty library. A damaged file or invalid data
    raises ValidationError, which main.py is responsible for handling.
    """
    path = Path(filename)

    if not path.exists():
        return LibraryData(books=[], users=[])

    text = path.read_text(encoding="utf-8")
    return LibraryData.model_validate_json(text)


def save_data(data: LibraryData, filename: str) -> None:
    """Save the library to a JSON file."""
    Path(filename).write_text(data.model_dump_json(indent=2), encoding="utf-8")