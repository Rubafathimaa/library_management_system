# 📚 Library Management System

A simple command-line library management system built in Python. It lets you add books, issue them to students, accept returns, and keep track of each book's history — all from a menu-driven terminal interface.

## Features

- **Add Book** — Register a new book with a unique ID and title.
- **Issue Book** — Issue an available book to a student. Automatically sets the issue date (today) and a due date (7 days later).
- **Return Book** — Mark an issued book as returned and reset it to "Available".
- **View Books** — List every book in the library along with its current status and (if issued) borrower details.
- **Search Book** — Look up a book by title and view its status and issue details.
- **Book History** — View the full issue/return log for a specific book.
- **Exit** — Close the program.

## Requirements

- Python 3.x (no external libraries required — uses only the built-in `datetime` module)

## How to Run

```bash
python library_management.py
```

You'll see a menu like this:

```
========== LIBRARY MANAGEMENT SYSTEM ==========
[1] Add Book
[2] Issue Book
[3] Return Book
[4] View Books
[5] Search Book
[6] Book History
[7] Exit
==============================================
```

Enter the number corresponding to the action you want, then follow the prompts.

## Usage Examples

### Adding a book
```
Enter your option: 1
Enter Book ID: 101
Enter Book Title: The Alchemist
Book Added Successfully
```

### Issuing a book
```
Enter your option: 2
Enter Book ID: 101
Enter Student ID: 1
Enter Student Name: Asha
Book Issued Successfully
Issue Date : 2026-06-28
Return Date : 2026-07-05
```

### Returning a book
```
Enter your option: 3
Enter Book ID: 101
Book Returned Successfully
Returned On : 2026-06-30
```

### Viewing book history
```
Enter your option: 6
Enter Book ID: 101
========== BOOK HISTORY ==========
Book ID : 101
Title : The Alchemist
Issued to Asha (Student ID: 1) on 2026-06-28
Returned by Asha on 2026-06-30
```

## How Data Is Stored

All data lives in memory in a single Python dictionary called `library`, keyed by `book_id`. Each entry looks like this:

```python
{
    "title": "The Alchemist",
    "status": "Available" | "Issued",
    "student_id": int or None,
    "student_name": str or None,
    "issue_date": date or None,
    "return_date": date or None,   # this is actually the *due* date
    "history": [list of past issue/return events as strings]
}
```



