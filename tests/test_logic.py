"""Unit tests for the core functions. Author: Advait."""
import os
import sys
import unittest
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from logic import calculate_fine, overdue_loans, search_books
from models import Library


class LibraryTests(unittest.TestCase):
    """Check fines, searching, and lending rules."""

    def setUp(self):
        """Create a small library for each test."""
        self.library = Library()
        self.library.add_book("111", "Python Basics", "Ana", 1)
        self.library.add_member("M1", "Budi")
        self.library.add_member("M2", "Citra")
        self.today = date(2026, 1, 1)

    def test_fine(self):
        """Only late days are charged."""
        self.assertEqual(calculate_fine(date(2026, 1, 8), date(2026, 1, 8)), 0)
        self.assertEqual(calculate_fine(date(2026, 1, 8), date(2026, 1, 10)), 2000)

    def test_search(self):
        """Search ignores capital letters."""
        self.assertEqual(len(search_books(self.library.books, "PYTHON")), 1)

    def test_no_copies_left(self):
        """A single copy cannot be lent twice."""
        self.assertTrue(self.library.borrow_book("M1", "111", self.today)[0])
        self.assertFalse(self.library.borrow_book("M2", "111", self.today)[0])

    def test_overdue_and_return(self):
        """A late loan is reported and the copy comes back."""
        self.library.borrow_book("M1", "111", self.today)
        late = overdue_loans(self.library.members, date(2026, 1, 10))
        self.assertEqual(late[0][3], 2000)
        self.library.return_book("M1", "111", date(2026, 1, 10))
        self.assertEqual(self.library.books["111"].available, 1)


if __name__ == "__main__":
    unittest.main()
