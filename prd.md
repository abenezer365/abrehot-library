##### Bookstore Management System (Console-Based Python Project)

### Project Description:
The Bookstore Management System is a console-based Python application designed to manage book records efficiently. It allows users to perform CRUD (Create, Read, Update, Delete) operations on a CSV file that stores book information. The system ensures data validation, making sure that inputs follow the correct format.

# Features:
1. Add Book:
Users can manually enter book details (ID, Title, Author, Price).
Input validation ensures:

Book ID must contain only numbers and characters.
Title must contain only alphabetic characters.
Author name must contain only alphabetic characters.
Price must be a numeric value.
The book details are stored in a CSV file.

2. View Books:
Displays all stored books in a tabular format using the tabulate library.
If no books are found, a message is displayed.

3. Search Book:
Allows users to search for a book by its ID.
If found, the book details are displayed in a table.
If not found, a message is shown.

4. Update Book:
Users can update a book's details by entering its ID.
The system validates the new inputs before updating the record.

5. Delete Book:
Users can delete a book from the records by entering its ID.
The book is removed from the CSV file if it exists.

6. Exit System:
Allows users to exit the system gracefully.

# Technology Used:

Programming Language: Python
File Handling: CSV (Comma-Separated Values)
Libraries Used:
csv (for handling CSV file operations)
tabulate (for displaying data in a structured table format)

How It Works:
1. The system initializes by creating a CSV file (books.csv) if it does not exist.
2. Users interact with a menu-driven interface to manage book records.
3. Input validation ensures data integrity.
4. The system reads, writes, updates, and deletes records from the CSV file based on user input.

# Use Case:
This project is ideal for small bookstores, students learning Python, or anyone looking to understand file handling, user input validation, and data manipulation in Python.

Bookstore Management System (Preview)
1. Add Book
2. View Books
3. Search Book
4. Update Book
5. Delete Book
6. Exit
Enter your choice: 1
Enter Book ID (alphanumeric):

Bookstore Management System
1. Add Book
2. View Books
3. Search Book
4. Update Book
5. Delete Book
6. Exit

Enter your choice:
"""