# Menedżer Biblioteki (Library Manager)

Prosty projekt w Pythonie do nauki programowania. Aplikacja pozwala na zarządzanie domową biblioteką książek z poziomu terminala.

## Funkcjonalności
- Dodawanie książek (Tytuł, Autor, Rok)
- Wyświetlanie listy wszystkich książek
- Wyszukiwanie książek po nazwisku autora
- Usuwanie książek
- Trwały zapis danych w pliku `library_data.json`

## Czego się nauczysz?
Ten projekt demonstruje:
1. **Podstawy**: Zmienne, pętle `while`, instrukcje warunkowe `if`.
2. **Wejście/Wyjście**: Użycie `input()` i `print()`.
3. **Funkcje**: Organizacja kodu w mniejsze bloki.
4. **Struktury Danych**: Listy i Słowniki.
5. **Obsługa Plików**: Zapis i odczyt formatu JSON.
6. **Programowanie Obiektowe (OOP)**: Klasy `Book` i `Library`.

## Jak uruchomić?

1. Upewnij się, że masz zainstalowanego Pythona (wersja 3.6+).
2. Uruchom plik `main.py` z katalogu `library_manager`:

```bash
python library_manager/main.py
```

## Struktura Plików

- `main.py`: Główny plik startowy. Zawiera menu i obsługę użytkownika.
- `library.py`: Zawiera klasy `Library` i `Book` (logika biznesowa).
- `utils.py`: Funkcje pomocnicze do obsługi plików.
