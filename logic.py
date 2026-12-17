import json
from datetime import date

FINE_PER_DAY = 2000


def calculate_fine(due, returned):
    """Return the fine in rupiah for a book returned after its due date."""
    late_days = (returned - due).days
    if late_days <= 0:
        return 0
    return late_days * FINE_PER_DAY


def search_books(books, keyword):
    """Return books whose title, author, or ISBN contains the keyword."""
    keyword = keyword.lower()
    matches = []
    for book in books.values():
        text = f"{book.isbn} {book.title} {book.author}".lower()
        if keyword in text:
            matches.append(book)
    return matches


def overdue_loans(members, today):
    """Return (member name, ISBN, due date, fine) for every late loan."""
    late = []
    for member in members.values():
        for isbn, due_text in member.loans.items():
            # ISO dates (YYYY-MM-DD)
            if due_text < today.isoformat():
                fine = calculate_fine(date.fromisoformat(due_text), today)
                late.append((member.name, isbn, due_text, fine))
    return late


def save_data(path, data):
    """Write data to a JSON file. Return True on success."""
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
        return True
    except OSError:
        return False


def load_data(path):
    """Read a JSON file. Return {} if missing, or None if unreadable."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except (OSError, ValueError):
        return None
