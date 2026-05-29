import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Add Book
def add_book():

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    quantity = int(input("Enter quantity: "))

    cursor.execute(
        "INSERT INTO books(title, author, quantity) VALUES (?, ?, ?)",
        (title, author, quantity)
    )

    conn.commit()

    print("Book added successfully!")

# View Books
def view_books():

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    print("\nBooks List:\n")

    for book in books:
        print(book)

# Add Member
def add_member():

    name = input("Enter member name: ")

    cursor.execute(
        "INSERT INTO members(name) VALUES (?)",
        (name,)
    )

    conn.commit()

    print("Member added successfully!")

# Issue Book
def issue_book():

    book_id = int(input("Enter Book ID: "))
    member_id = int(input("Enter Member ID: "))

    cursor.execute(
        "INSERT INTO issued_books(book_id, member_id) VALUES (?, ?)",
        (book_id, member_id)
    )

    cursor.execute(
        "UPDATE books SET quantity = quantity - 1 WHERE id = ?",
        (book_id,)
    )

    conn.commit()

    print("Book issued successfully!")

# Return Book
def return_book():

    book_id = int(input("Enter Book ID: "))
    member_id = int(input("Enter Member ID: "))

    cursor.execute(
        "DELETE FROM issued_books WHERE book_id = ? AND member_id = ?",
        (book_id, member_id)
    )

    cursor.execute(
        "UPDATE books SET quantity = quantity + 1 WHERE id = ?",
        (book_id,)
    )

    conn.commit()

    print("Book returned successfully!")

# Menu
while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Add Member")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        add_member()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")

conn.close()