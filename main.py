import sys
import os

# Dodajemy bieżący katalog do ścieżki Pythona, aby móc importować moduły
# gdy uruchamiamy skrypt bezpośrednio
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from library_manager.library import Library

# --- Etap 3: Funkcje i Główna Pętla ---

def print_menu():
    print("\n=== Menedżer Biblioteki ===")
    print("1. Dodaj książkę")
    print("2. Wyświetl wszystkie książki")
    print("3. Szukaj po autorze")
    print("4. Usuń książkę")
    print("5. Zapisz i Wyjdź")
    print("===========================")

def get_valid_year():
    """Pomocnicza funkcja do pobierania poprawnego roku (Etap 1: Input/Output)."""
    while True:
        try:
            year = int(input("Podaj rok wydania: "))
            if 1000 <= year <= 2030:
                return year
            print("Proszę podać realny rok (1000-2030).")
        except ValueError:
            print("To nie jest liczba. Spróbuj ponownie.")

def main():
    library = Library()

    while True:
        print_menu()
        choice = input("Wybierz opcję (1-5): ")

        if choice == '1':
            title = input("Podaj tytuł: ")
            author = input("Podaj autora: ")
            year = get_valid_year()
            library.add_book(title, author, year)
        
        elif choice == '2':
            library.list_books()
        
        elif choice == '3':
            author = input("Podaj fragment nazwiska autora: ")
            library.find_books_by_author(author)
            
        elif choice == '4':
            library.list_books()
            try:
                idx = int(input("Podaj numer książki do usunięcia: "))
                library.remove_book(idx)
            except ValueError:
                print("Błąd: Proszę podać numer.")

        elif choice == '5':
            library.save_books()
            print("Do zobaczenia!")
            break
        
        else:
            print("Nieznana opcja. Spróbuj ponownie.")

if __name__ == "__main__":
    main()
