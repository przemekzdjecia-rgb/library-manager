import json
import os

# --- Etap 4: Obsługa Plików ---
# Ten plik zawiera funkcje pomocnicze do zapisu i odczytu danych.
# Używamy modułu 'json' do serializacji (zamiany obiektów Python na tekst)
# i deserializacji (zamiany tekstu na obiekty Python).

DB_FILE = "library_data.json"

def load_data():
    """Wczytuje dane z pliku JSON. Zwraca pustą listę, jeśli plik nie istnieje."""
    if not os.path.exists(DB_FILE):
        return []
    
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print(f"Błąd odczytu pliku {DB_FILE}. Zwracam pustą bazę.")
        return []

def save_data(data):
    """Zapisuje listę słowników do pliku JSON."""
    try:
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print("Dane zostały pomyślnie zapisane.")
    except IOError as e:
        print(f"Błąd zapisu do pliku: {e}")
