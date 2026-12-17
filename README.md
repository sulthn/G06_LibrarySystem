# G06 Library Management System

Computational Thinking-05 \
G6

| Name | Student ID |
|---|---|
| Fathidhia Athamaheera | 2606819695 |
| Sulthan Naufalino Yahya | 2606780062 |
| Advait Shinde | 2606818742 |

A text-menu application for a small library. It adds books, registers members, lends and returns books, searches the collection, and reports overdue loans with fines.

- Loan period: 7 days
- Loan limit: 3 books per member
- Late fine: Rp2,000 per day

Repo link: https://github.com/sulthn/G06_LibrarySystem

## Running

Python 3.10 and newer

```
python main.py
```

Run tests:

```
python -m unittest discover -s tests
```

Data is saved to `library_data.json` when you exit through the menu (option 0), and loaded on the next run.

## Files

| File | Contents |
|---|---|
| `main.py` | Menu and program flow |
| `ui.py` | Input validation and table output |
| `models.py` | `Book`, `Member`, `Library` classes |
| `logic.py` | Fines, search, overdue report, file handling |
| `tests/test_logic.py` | Unit tests |

## Where each required element appears

| Element | Location |
|---|---|
| `if`/`else` selection | `models.py`: `Library.borrow_book`; `logic.py`: `calculate_fine` |
| `match`/`case` | `main.py`: `handle_choice` |
| Dictionary | `models.py`: `Library.books`, `Library.members`, `Member.loans` |
| List | `models.py`: `Library.history`; `logic.py`: `search_books` |
| Tuple | `models.py`: history records; `logic.py`: overdue records |
| `for` loop | `logic.py`: `search_books`, `overdue_loans` |
| `while` loop | `main.py`: `main`; `ui.py`: `get_text`, `get_int`, `get_date` |
| Functions with parameters and returns | `logic.py`: `calculate_fine`, `search_books`, `overdue_loans`; `ui.py`: `get_int`, `format_table` |
| Classes | `models.py`: `Book`, `Member`, `Library` |
| Object interaction | `Library` creates and uses `Book` and `Member` objects |
| Input validation | `ui.py`; `logic.py`: `load_data` |

## AI tools and credits

We used Claude (by Anthropic) for use in debugging and initial topic considerations.
