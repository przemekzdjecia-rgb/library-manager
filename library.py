from typing import List, Dict, Optional
from .utils import load_data, save_data

# --- Etap 5: Programowanie Obiektowe (OOP) ---
# Zamiast luźnych funkcji i słowników, używamy Klas do grupowania danych i zachowań.

class Book:
    """Reprezentuje pojedynczą książkę."""
    def __init__(self, title: str, author: str, year: int):
        self.title = title
        self.author = author
        self.year = year
        self.is_borrowed = False

    def to_dict(self) -> Dict:
        """Konwertuje obiekt na słownik (potrzebne do zapisu JSON)."""
        return {
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "is_borrowed": self.is_borrowed
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Book':
        """Tworzy obiekt Book na podstawie słownika."""
        book = cls(data["title"], data["author"], data["year"])
        book.is_borrowed = data.get("is_borrowed", False)
        return book

    def __str__(self):
        """Reprezentacja napisowa obiektu (dla print)."""
        status = "[Wypożyczona]" if self.is_borrowed else "[Dostępna]"
        return f"{self.title} - {self.author} ({self.year}) {status}"


class Library:
    """Zarządza kolekcją książek."""
    def __init__(self):
        self.books: List[Book] = []
        self._load_books()

    def _load_books(self):
        """Wczytuje książki z pliku przy starcie używając utils.py."""
        data = load_data()
        self.books = [Book.from_dict(item) for item in data]

    def save_books(self):
        """Zapisuje obecny stan biblioteki do pliku."""
        data = [book.to_dict() for book in self.books]
        save_data(data)

    def add_book(self, title: str, author: str, year: int):
        """Dodaje nową książkę do biblioteki."""
        new_book = Book(title, author, year)
        self.books.append(new_book)
        print(f"Dodano książkę: {title}")

    def list_books(self):
        """Wyświetla wszystkie książki."""
        if not self.books:
            print("Biblioteka jest pusta.")
            return
        
        print("\n--- Lista Książek ---")
        for idx, book in enumerate(self.books, 1):
            print(f"{idx}. {book}")
        print("---------------------")

    def find_books_by_author(self, author: str):
        """Wyszukuje książki danego autora."""
        found = [book for book in self.books if author.lower() in book.author.lower()]
        if not found:
            print(f"Nie znaleziono książek autora: {author}")
        else:
            print(f"\nZnaleziono {len(found)} książek:")
            for book in found:
                print(book)

    def remove_book(self, index: int):
        """Usuwa książkę po indeksie (1-based)."""
        if 1 <= index <= len(self.books):
            removed = self.books.pop(index - 1)
            print(f"Usunięto książkę: {removed.title}")
        else:
            print("Nieprawidłowy numer książki.")
