
from typing import Annotated, ClassVar, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


def clean_text(value: str) -> str:
    """Remove spaces from both ends and reject empty text."""
    value = value.strip()

    if not value:
        raise ValueError("Text cannot be empty")

    return value


class Book(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    isbn: str
    title: str
    author: str
    pages: Annotated[int, Field(gt=0)]
    category: Literal["fiction", "science", "history"]
    is_available: bool = True

    @field_validator("title", "author")
    @classmethod
    def check_text(cls, value: str) -> str:
        return clean_text(value)

    @field_validator("isbn")
    @classmethod
    def check_isbn(cls, value: str) -> str:
        value = value.strip()

        if len(value) != 13 or not value.isdigit():
            raise ValueError("ISBN must contain exactly 13 digits")

        return value

    def __str__(self) -> str:
        status = "available" if self.is_available else "borrowed"

        return (
            f"{self.title} by {self.author} "
            f"({self.isbn}) - {status}"
        )


class User(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    MAX_BOOKS: ClassVar[int] = 3

    user_id: str
    name: str
    borrowed_isbns: list[str] = []

    @field_validator("user_id", "name")
    @classmethod
    def check_text(cls, value: str) -> str:
        return clean_text(value)

    def __str__(self) -> str:
        return (
            f"{self.name} "
            f"(ID: {self.user_id}) - "
            f"Borrowed books: {len(self.borrowed_isbns)}/{self.MAX_BOOKS}"
        )


class LibraryData(BaseModel):
    books: list[Book]
    users: list[User]
