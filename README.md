# 📖 Library Management System

A Python-based **command-line Library Management System** that demonstrates core data structures and algorithms including **Binary Search**, **Bubble Sort**, **Merge Sort**, **Lists**, and **Dictionaries**.

---

## 📌 Features

- ➕ Add new books to the library
- 📚 Display all books sorted by **Title** (Bubble Sort) or **Author** (Merge Sort)
- 🔍 Search books by title using **Binary Search**
- 📤 Issue books to members
- 📥 Return issued books
- 📋 View all currently issued books
- 🗑️ Delete books from the library

---

## 🧠 Algorithms & Concepts Used

| Concept | Where Used |
|---|---|
| `List` | Main library data store |
| `Dictionary` | Issued books tracking (`book_id → member info`) |
| `Binary Search` | Searching books by title |
| `Bubble Sort` | Sorting books alphabetically by title |
| `Merge Sort` | Sorting books alphabetically by author |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x

### Run the Program

```bash
python library_management.py
```

---

## 🖥️ Sample Output

### ▶ Adding Books (on startup)
```
✅ Book 'The Alchemist' added successfully with ID 1.
✅ Book 'Clean Code' added successfully with ID 2.
✅ Book 'Data Structures' added successfully with ID 3.
✅ Book 'Atomic Habits' added successfully with ID 4.
✅ Book 'Python Crash Course' added successfully with ID 5.
```

---

### ▶ Main Menu
```
==================================================
       📖 LIBRARY MANAGEMENT SYSTEM
==================================================
 1. Add Book
 2. Display All Books (by Title)
 3. Display All Books (by Author)
 4. Search Book by Title
 5. Issue Book
 6. Return Book
 7. View Issued Books
 8. Delete Book
 0. Exit
==================================================
```

---

### ▶ Display All Books — Sorted by Title (Bubble Sort)
```
📚 All Books (Sorted by Title):
----------------------------------------------------------------------
ID    Title                     Author               Genre        Available
----------------------------------------------------------------------
4     Atomic Habits             James Clear          Self-Help    2
2     Clean Code                Robert Martin        Technology   2
3     Data Structures           Mark Weiss           Education    4
5     Python Crash Course       Eric Matthes         Technology   3
1     The Alchemist             Paulo Coelho         Fiction      3
----------------------------------------------------------------------
```

---

### ▶ Display All Books — Sorted by Author (Merge Sort)
```
📚 All Books (Sorted by Author):
----------------------------------------------------------------------
ID    Title                     Author               Genre        Available
----------------------------------------------------------------------
5     Python Crash Course       Eric Matthes         Technology   3
4     Atomic Habits             James Clear          Self-Help    2
3     Data Structures           Mark Weiss           Education    4
1     The Alchemist             Paulo Coelho         Fiction      3
2     Clean Code                Robert Martin        Technology   2
----------------------------------------------------------------------
```

---

### ▶ Search Book by Title (Binary Search)
```
🔍 Book Found:
   ID      : 2
   Title   : Clean Code
   Author  : Robert Martin
   Genre   : Technology
   Copies  : 2
   Available: 2

❌ Book 'Harry Potter' not found.
```

---

### ▶ Issue Books to Members
```
✅ 'The Alchemist' issued to Alice on 2025-05-10.
✅ 'Data Structures' issued to Bob on 2025-05-10.
```

---

### ▶ View Currently Issued Books
```
📋 Currently Issued Books:
------------------------------------------------------------
Book ID    Title                     Member          Issue Date
------------------------------------------------------------
1          The Alchemist             Alice           2025-05-10
3          Data Structures           Bob             2025-05-10
------------------------------------------------------------
```

---

### ▶ Return a Book
```
✅ 'The Alchemist' returned by Alice (Issued on: 2025-05-10).

📋 Currently Issued Books:
------------------------------------------------------------
Book ID    Title                     Member          Issue Date
------------------------------------------------------------
3          Data Structures           Bob             2025-05-10
------------------------------------------------------------
```

---

## 📁 Project Structure

```
library_management.py
│
├── DATA STORE
│   ├── library          → List of book dictionaries
│   └── issued_books     → Dict mapping book_id to member & issue date
│
├── HELPER FUNCTIONS
│   ├── get_book_by_id()          → Linear search by ID
│   ├── binary_search_by_title()  → Binary search (sorted list)
│   ├── bubble_sort_by_title()    → O(n²) sort by title
│   └── merge_sort_by_author()    → O(n log n) sort by author
│
└── CORE FUNCTIONS
    ├── add_book()
    ├── display_all_books()
    ├── search_book()
    ├── issue_book()
    ├── return_book()
    ├── delete_book()
    └── view_issued_books()
```

---

## 📚 Sample Books (Preloaded)

| ID | Title | Author | Genre | Copies |
|----|-------|--------|-------|--------|
| 1 | The Alchemist | Paulo Coelho | Fiction | 3 |
| 2 | Clean Code | Robert Martin | Technology | 2 |
| 3 | Data Structures | Mark Weiss | Education | 4 |
| 4 | Atomic Habits | James Clear | Self-Help | 2 |
| 5 | Python Crash Course | Eric Matthes | Technology | 3 |

---

## 🛠️ Built With

- **Python 3** — Core language
- **datetime** — For tracking issue dates
- No external libraries required

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
