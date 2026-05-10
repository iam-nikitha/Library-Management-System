"""
Library Management System
Uses: Lists, Dictionaries, Binary Search, Sorting Algorithms
"""

import datetime

# ===================== DATA STORE =====================
library = []  # List of book dictionaries
issued_books = {}  # {book_id: {member, issue_date}}
next_id = 1

# ===================== HELPER FUNCTIONS =====================

def get_book_by_id(book_id):
    for book in library:
        if book["id"] == book_id:
            return book
    return None

def binary_search_by_title(title):
    """Binary search on sorted list by title"""
    sorted_books = sorted(library, key=lambda x: x["title"].lower())
    low, high = 0, len(sorted_books) - 1
    title = title.lower()
    while low <= high:
        mid = (low + high) // 2
        mid_title = sorted_books[mid]["title"].lower()
        if mid_title == title:
            return sorted_books[mid]
        elif mid_title < title:
            low = mid + 1
        else:
            high = mid - 1
    return None

def bubble_sort_by_title(books):
    """Bubble sort books by title"""
    books = books.copy()
    n = len(books)
    for i in range(n):
        for j in range(0, n - i - 1):
            if books[j]["title"].lower() > books[j + 1]["title"].lower():
                books[j], books[j + 1] = books[j + 1], books[j]
    return books

def merge_sort_by_author(books):
    """Merge sort books by author"""
    if len(books) <= 1:
        return books
    mid = len(books) // 2
    left = merge_sort_by_author(books[:mid])
    right = merge_sort_by_author(books[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i]["author"].lower() <= right[j]["author"].lower():
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# ===================== CORE FUNCTIONS =====================

def add_book(title, author, genre, copies):
    global next_id
    book = {
        "id": next_id,
        "title": title,
        "author": author,
        "genre": genre,
        "copies": copies,
        "available": copies
    }
    library.append(book)
    print(f"\n✅ Book '{title}' added successfully with ID {next_id}.")
    next_id += 1

def display_all_books(sort_by="title"):
    if not library:
        print("\n📚 No books in the library.")
        return
    if sort_by == "author":
        books = merge_sort_by_author(library)
        print("\n📚 All Books (Sorted by Author):")
    else:
        books = bubble_sort_by_title(library)
        print("\n📚 All Books (Sorted by Title):")
    print("-" * 70)
    print(f"{'ID':<5} {'Title':<25} {'Author':<20} {'Genre':<12} {'Available'}")
    print("-" * 70)
    for b in books:
        status = b["available"] if b["available"] > 0 else "Not Available"
        print(f"{b['id']:<5} {b['title']:<25} {b['author']:<20} {b['genre']:<12} {status}")
    print("-" * 70)

def search_book(title):
    result = binary_search_by_title(title)
    if result:
        print(f"\n🔍 Book Found:")
        print(f"   ID      : {result['id']}")
        print(f"   Title   : {result['title']}")
        print(f"   Author  : {result['author']}")
        print(f"   Genre   : {result['genre']}")
        print(f"   Copies  : {result['copies']}")
        print(f"   Available: {result['available']}")
    else:
        print(f"\n❌ Book '{title}' not found.")

def issue_book(book_id, member_name):
    book = get_book_by_id(book_id)
    if not book:
        print("\n❌ Book not found.")
        return
    if book["available"] == 0:
        print(f"\n❌ '{book['title']}' is not available right now.")
        return
    if book_id in issued_books:
        print(f"\n⚠️ This copy is already issued.")
        return
    book["available"] -= 1
    issued_books[book_id] = {
        "member": member_name,
        "issue_date": datetime.date.today().strftime("%Y-%m-%d")
    }
    print(f"\n✅ '{book['title']}' issued to {member_name} on {issued_books[book_id]['issue_date']}.")

def return_book(book_id):
    book = get_book_by_id(book_id)
    if not book:
        print("\n❌ Book not found.")
        return
    if book_id not in issued_books:
        print(f"\n⚠️ This book was not issued.")
        return
    member = issued_books[book_id]["member"]
    issue_date = issued_books[book_id]["issue_date"]
    book["available"] += 1
    del issued_books[book_id]
    print(f"\n✅ '{book['title']}' returned by {member} (Issued on: {issue_date}).")

def delete_book(book_id):
    global library
    book = get_book_by_id(book_id)
    if not book:
        print("\n❌ Book not found.")
        return
    if book_id in issued_books:
        print(f"\n⚠️ Cannot delete. Book is currently issued to {issued_books[book_id]['member']}.")
        return
    library = [b for b in library if b["id"] != book_id]
    print(f"\n✅ Book '{book['title']}' deleted successfully.")

def view_issued_books():
    if not issued_books:
        print("\n📋 No books currently issued.")
        return
    print("\n📋 Currently Issued Books:")
    print("-" * 60)
    print(f"{'Book ID':<10} {'Title':<25} {'Member':<15} {'Issue Date'}")
    print("-" * 60)
    for book_id, info in issued_books.items():
        book = get_book_by_id(book_id)
        title = book["title"] if book else "Unknown"
        print(f"{book_id:<10} {title:<25} {info['member']:<15} {info['issue_date']}")
    print("-" * 60)

# ===================== PRELOAD SAMPLE DATA =====================

def load_sample_data():
    add_book("The Alchemist", "Paulo Coelho", "Fiction", 3)
    add_book("Clean Code", "Robert Martin", "Technology", 2)
    add_book("Data Structures", "Mark Weiss", "Education", 4)
    add_book("Atomic Habits", "James Clear", "Self-Help", 2)
    add_book("Python Crash Course", "Eric Matthes", "Technology", 3)

# ===================== MENU =====================

def menu():
    print("\n" + "=" * 50)
    print("       📖 LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)
    print(" 1. Add Book")
    print(" 2. Display All Books (by Title)")
    print(" 3. Display All Books (by Author)")
    print(" 4. Search Book by Title")
    print(" 5. Issue Book")
    print(" 6. Return Book")
    print(" 7. View Issued Books")
    print(" 8. Delete Book")
    print(" 0. Exit")
    print("=" * 50)

def main():
    load_sample_data()
    while True:
        menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            genre = input("Genre: ").strip()
            copies = int(input("Number of copies: ").strip())
            add_book(title, author, genre, copies)

        elif choice == "2":
            display_all_books(sort_by="title")

        elif choice == "3":
            display_all_books(sort_by="author")

        elif choice == "4":
            title = input("Enter book title to search: ").strip()
            search_book(title)

        elif choice == "5":
            display_all_books()
            book_id = int(input("Enter Book ID to issue: ").strip())
            member = input("Enter member name: ").strip()
            issue_book(book_id, member)

        elif choice == "6":
            view_issued_books()
            book_id = int(input("Enter Book ID to return: ").strip())
            return_book(book_id)

        elif choice == "7":
            view_issued_books()

        elif choice == "8":
            display_all_books()
            book_id = int(input("Enter Book ID to delete: ").strip())
            delete_book(book_id)

        elif choice == "0":
            print("\n👋 Exiting Library Management System. Goodbye!")
            break

        else:
            print("\n⚠️ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
