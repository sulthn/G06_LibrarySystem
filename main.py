from datetime import date

from logic import load_data, overdue_loans, save_data, search_books
from models import Library
from ui import format_table, get_date, get_int, get_text

DATA_FILE = "library_data.json"

MENU = """
=== LIBRARY MANAGEMENT ===
1. Add book
2. Register member
3. Borrow book
4. Return book
5. Search books
6. List books
7. List members
8. Overdue report
0. Save and exit"""


def book_rows(books):
    """Turn Book objects into table rows."""
    return [(b.isbn, b.title, b.author, f"{b.available}/{b.total}")
            for b in books]


def show_books(books):
    """Print books as a table."""
    print(format_table(["ISBN", "Title", "Author", "Available"],
                       book_rows(books)))


def handle_choice(library, choice):
    """Run one menu action. Return False when the user wants to exit."""
    match choice:
        case 1:
            _, message = library.add_book(
                get_text("ISBN: "), get_text("Title: "),
                get_text("Author: "), get_int("Copies (1-100): ", 1, 100))
            print(message)
        case 2:
            _, message = library.add_member(
                get_text("Member ID: "), get_text("Name: "))
            print(message)
        case 3:
            _, message = library.borrow_book(
                get_text("Member ID: "), get_text("ISBN: "), date.today())
            print(message)
        case 4:
            _, message = library.return_book(
                get_text("Member ID: "), get_text("ISBN: "),
                get_date("Return date (YYYY-MM-DD, blank = today): "))
            print(message)
        case 5:
            show_books(search_books(library.books, get_text("Keyword: ")))
        case 6:
            show_books(library.books.values())
        case 7:
            rows = [(m.member_id, m.name, ", ".join(m.loans) or "-")
                    for m in library.members.values()]
            print(format_table(["ID", "Name", "Borrowed ISBNs"], rows))
        case 8:
            day = get_date("Check date (YYYY-MM-DD, blank = today): ")
            print(format_table(["Member", "ISBN", "Due date", "Fine (Rp)"],
                               overdue_loans(library.members, day)))
        case 0:
            return False
    return True


def main():
    """Load data, run the menu loop, then save."""
    library = Library()
    data = load_data(DATA_FILE)
    if data is None:
        print(f"Cannot read {DATA_FILE}. Fix or rename it, then try again.")
        return
    library.load_dict(data)

    running = True
    try:
        while running:
            print(MENU)
            running = handle_choice(library, get_int("Choose (0-8): ", 0, 8))
    except (KeyboardInterrupt, EOFError):
        print("\nClosing...")

    if save_data(DATA_FILE, library.to_dict()):
        print("Data saved.")
    else:
        print("Could not save the data.")


if __name__ == "__main__":
    main()
