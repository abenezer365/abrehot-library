import csv
import os
from tabulate import tabulate


# =========================
# Configuration
# =========================

CSV_FILE = "books.csv"
FIELDS = ["book_id", "title", "author", "price"]


# =========================
# File Management
# =========================

def initialize_file():
    """Create the CSV file with headers if it does not exist."""

    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_books():
    """Load all books from the CSV file."""

    initialize_file()

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_books(books):
    """Save all books to the CSV file."""

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(books)


# =========================
# Validation
# =========================

def validate_book_id(book_id):
    """Validate book ID."""

    if not book_id:
        return False, "Book ID cannot be empty."

    if not book_id.isalnum():
        return False, "Book ID must contain only letters and numbers."

    return True, ""


def validate_title(title):
    """Validate book title."""

    if not title.strip():
        return False, "Title cannot be empty."

    # Allow spaces between words.
    if not all(character.isalpha() or character.isspace() for character in title):
        return False, "Title must contain only alphabetic characters and spaces."

    return True, ""


def validate_author(author):
    """Validate author name."""

    if not author.strip():
        return False, "Author name cannot be empty."

    if not all(character.isalpha() or character.isspace() for character in author):
        return False, "Author name must contain only alphabetic characters and spaces."

    return True, ""


def validate_price(price):
    """Validate book price."""

    try:
        value = float(price)

        if value < 0:
            return False, "Price cannot be negative."

        return True, ""

    except ValueError:
        return False, "Price must be a numeric value."


# =========================
# Display
# =========================

def display_header():
    """Display application title."""

    print("\n" + "=" * 60)
    print("              BOOKSTORE MANAGEMENT SYSTEM")
    print("=" * 60)


def display_menu():
    """Display main menu."""

    print("\n1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Exit")


def display_books(books):
    """Display books in a table."""

    if not books:
        print("\nNo books found.")
        return

    table = []

    for book in books:
        table.append([
            book["book_id"],
            book["title"],
            book["author"],
            f"{float(book['price']):.2f}"
        ])

    print()
    print(
        tabulate(
            table,
            headers=["ID", "Title", "Author", "Price"],
            tablefmt="grid"
        )
    )


# =========================
# Add Book
# =========================

def add_book():
    """Add a new book."""

    print("\n--- Add Book ---")

    books = load_books()

    # Book ID
    while True:
        book_id = input("Enter Book ID (alphanumeric): ").strip()

        valid, message = validate_book_id(book_id)

        if not valid:
            print(f"Error: {message}")
            continue

        if any(book["book_id"].lower() == book_id.lower() for book in books):
            print("Error: A book with this ID already exists.")
            continue

        break

    # Title
    while True:
        title = input("Enter Book Title: ").strip()

        valid, message = validate_title(title)

        if not valid:
            print(f"Error: {message}")
            continue

        break

    # Author
    while True:
        author = input("Enter Author Name: ").strip()

        valid, message = validate_author(author)

        if not valid:
            print(f"Error: {message}")
            continue

        break

    # Price
    while True:
        price = input("Enter Book Price: ").strip()

        valid, message = validate_price(price)

        if not valid:
            print(f"Error: {message}")
            continue

        price = f"{float(price):.2f}"
        break

    new_book = {
        "book_id": book_id,
        "title": title,
        "author": author,
        "price": price
    }

    books.append(new_book)
    save_books(books)

    print("\nBook added successfully.")


# =========================
# View Books
# =========================

def view_books():
    """Display all books."""

    print("\n--- All Books ---")

    books = load_books()

    display_books(books)


# =========================
# Search Book
# =========================

def search_book():
    """Search for a book by ID."""

    print("\n--- Search Book ---")

    books = load_books()

    if not books:
        print("\nNo books found.")
        return

    book_id = input("Enter Book ID: ").strip()

    found_book = None

    for book in books:
        if book["book_id"].lower() == book_id.lower():
            found_book = book
            break

    if found_book:
        display_books([found_book])
    else:
        print(f"\nNo book found with ID '{book_id}'.")


# =========================
# Update Book
# =========================

def update_book():
    """Update an existing book."""

    print("\n--- Update Book ---")

    books = load_books()

    if not books:
        print("\nNo books found.")
        return

    book_id = input("Enter Book ID to update: ").strip()

    book_index = None

    for index, book in enumerate(books):
        if book["book_id"].lower() == book_id.lower():
            book_index = index
            break

    if book_index is None:
        print(f"\nNo book found with ID '{book_id}'.")
        return

    old_book = books[book_index]

    print("\nCurrent information:")
    display_books([old_book])

    print("\nEnter the new information.")
    print("Press Enter to keep the current value.")

    # Title
    while True:
        title = input(f"Title [{old_book['title']}]: ").strip()

        if not title:
            title = old_book["title"]
            break

        valid, message = validate_title(title)

        if valid:
            break

        print(f"Error: {message}")

    # Author
    while True:
        author = input(f"Author [{old_book['author']}]: ").strip()

        if not author:
            author = old_book["author"]
            break

        valid, message = validate_author(author)

        if valid:
            break

        print(f"Error: {message}")

    # Price
    while True:
        price = input(f"Price [{old_book['price']}]: ").strip()

        if not price:
            price = old_book["price"]
            break

        valid, message = validate_price(price)

        if valid:
            price = f"{float(price):.2f}"
            break

        print(f"Error: {message}")

    books[book_index] = {
        "book_id": old_book["book_id"],
        "title": title,
        "author": author,
        "price": price
    }

    save_books(books)

    print("\nBook updated successfully.")


# =========================
# Delete Book
# =========================

def delete_book():
    """Delete a book by ID."""

    print("\n--- Delete Book ---")

    books = load_books()

    if not books:
        print("\nNo books found.")
        return

    book_id = input("Enter Book ID to delete: ").strip()

    book_to_delete = None

    for book in books:
        if book["book_id"].lower() == book_id.lower():
            book_to_delete = book
            break

    if book_to_delete is None:
        print(f"\nNo book found with ID '{book_id}'.")
        return

    print("\nBook found:")
    display_books([book_to_delete])

    confirmation = input("\nAre you sure you want to delete this book? (y/n): ").strip().lower()

    if confirmation != "y":
        print("\nDelete operation cancelled.")
        return

    books.remove(book_to_delete)
    save_books(books)

    print("\nBook deleted successfully.")


# =========================
# Main Application
# =========================

def main():
    """Run the bookstore management system."""

    initialize_file()

    while True:
        display_header()
        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            update_book()

        elif choice == "5":
            delete_book()

        elif choice == "6":
            print("\nThank you for using Bookstore Management System.")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select a number from 1 to 6.")

        input("\nPress Enter to continue...")


# =========================
# Program Entry Point
# =========================

if __name__ == "__main__":
    main()