from datetime import date


def get_text(prompt):
    """Ask until the user types something that is not empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")


def get_int(prompt, low, high):
    """Ask until the user types a whole number from low to high."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"Enter a number from {low} to {high}.")


def get_date(prompt):
    """Ask for a date (YYYY-MM-DD). A blank answer means today."""
    while True:
        value = input(prompt).strip()
        if not value:
            return date.today()
        try:
            return date.fromisoformat(value)
        except ValueError:
            print("Use the format YYYY-MM-DD.")


def format_table(headers, rows):
    """Return the headers and rows as aligned text."""
    if not rows:
        return "No records found."
    table = [headers] + [[str(cell) for cell in row] for row in rows]
    widths = [max(len(cell) for cell in column) for column in zip(*table)]
    lines = []
    for row in table:
        cells = [cell.ljust(width) for cell, width in zip(row, widths)]
        lines.append(" | ".join(cells))
    lines.insert(1, "-+-".join("-" * width for width in widths))
    return "\n".join(lines)
