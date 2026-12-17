"""Data classes for the library system. Author: Sulthan."""
from datetime import date, timedelta

from logic import calculate_fine

LOAN_DAYS = 7
MAX_LOANS = 3


class Book:
    """A book title and the number of copies the library owns."""

    def __init__(self, isbn, title, author, total, available=None):
        """Create a book; all copies are available unless stated."""
        self.isbn = isbn
        self.title = title
        self.author = author
        self.total = total
        self.available = total if available is None else available

    def check_out(self):
        """Take one copy off the shelf. Return False if none are left."""
        if self.available <= 0:
            return False
        self.available -= 1
        return True

    def check_in(self):
        """Put one copy back, never exceeding the number owned."""
        self.available = min(self.available + 1, self.total)

    def to_dict(self):
        """Return the book as a dictionary for saving."""
        return dict(vars(self))


class Member:
    """A library member and the books they currently hold."""

    def __init__(self, member_id, name, loans=None):
        """Create a member. loans maps ISBN to due date (ISO text)."""
        self.member_id = member_id
        self.name = name
        self.loans = {} if loans is None else loans

    def can_borrow(self, isbn):
        """Return (allowed, reason) for borrowing this ISBN."""
        if isbn in self.loans:
            return (False, "Member already has this book.")
        if len(self.loans) >= MAX_LOANS:
            return (False, f"Loan limit of {MAX_LOANS} reached.")
        return (True, "")

    def add_loan(self, isbn, due):
        """Record a borrowed book and its due date."""
        self.loans[isbn] = due.isoformat()

    def remove_loan(self, isbn):
        """Remove a loan and return its due date."""
        return date.fromisoformat(self.loans.pop(isbn))

    def to_dict(self):
        """Return the member as a dictionary for saving."""
        return dict(vars(self))


class Library:
    """Holds all books and members and handles lending."""

    def __init__(self):
        """Start with an empty library."""
        self.books = {}    # keyed by ISBN for direct lookup
        self.members = {}  # keyed by member ID
        self.history = []  # list of (date, action, member_id, isbn) tuples

    def add_book(self, isbn, title, author, copies):
        """Add a new book. Return (success, message)."""
        if isbn in self.books:
            return (False, "That ISBN already exists.")
        self.books[isbn] = Book(isbn, title, author, copies)
        return (True, "Book added.")

    def add_member(self, member_id, name):
        """Register a new member. Return (success, message)."""
        if member_id in self.members:
            return (False, "That member ID already exists.")
        self.members[member_id] = Member(member_id, name)
        return (True, "Member registered.")

    def borrow_book(self, member_id, isbn, today):
        """Lend a book to a member. Return (success, message)."""
        if member_id not in self.members:
            return (False, "Member not found.")
        if isbn not in self.books:
            return (False, "Book not found.")

        member = self.members[member_id]
        allowed, reason = member.can_borrow(isbn)
        if not allowed:
            return (False, reason)
        if not self.books[isbn].check_out():
            return (False, "No copies available.")

        due = today + timedelta(days=LOAN_DAYS)
        member.add_loan(isbn, due)
        self.history.append((today.isoformat(), "borrow", member_id, isbn))
        return (True, f"Borrowed. Due date: {due}")

    def return_book(self, member_id, isbn, today):
        """Take a book back and report any fine. Return (success, message)."""
        member = self.members.get(member_id)
        if member is None or isbn not in member.loans:
            return (False, "No matching loan found.")

        # The borrow date is derived from the due date to block impossible returns
        borrowed = date.fromisoformat(member.loans[isbn]) - timedelta(LOAN_DAYS)
        if today < borrowed:
            return (False, f"Return date cannot be before {borrowed}.")

        fine = calculate_fine(member.remove_loan(isbn), today)
        self.books[isbn].check_in()
        self.history.append((today.isoformat(), "return", member_id, isbn))
        return (True, f"Returned. Fine: Rp{fine:,}")

    def to_dict(self):
        """Return the whole library as plain data for saving."""
        return {
            "books": [book.to_dict() for book in self.books.values()],
            "members": [member.to_dict() for member in self.members.values()],
            "history": self.history,
        }

    def load_dict(self, data):
        """Rebuild the library from saved data."""
        for item in data.get("books", []):
            self.books[item["isbn"]] = Book(**item)
        for item in data.get("members", []):
            self.members[item["member_id"]] = Member(**item)
        # JSON turns tuples into lists, so convert them back
        self.history = [tuple(row) for row in data.get("history", [])]
