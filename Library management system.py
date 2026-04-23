# Library Management System

library = {}  
# Function to add a book
def add_book():
    book_id = input("Enter Book ID: ")
    if book_id in library:
        print("❌ Book ID already exists!")
        return
    
    title = input("Enter Book Title: ")
    library[book_id] = {"title": title, "issued": False}
    print("✅ Book added successfully!")

# Function to issue a book
def issue_book():
    book_id = input("Enter Book ID to issue: ")
    
    if book_id not in library:
        print("❌ Book not found!")
    elif library[book_id]["issued"]:
        print("⚠️ Book is already issued!")
    else:
        library[book_id]["issued"] = True
        print("✅ Book issued successfully!")

# Function to return a book
def return_book():
    book_id = input("Enter Book ID to return: ")
    
    if book_id not in library:
        print("❌ Book not found!")
    elif not library[book_id]["issued"]:
        print("⚠️ This book was not issued!")
    else:
        library[book_id]["issued"] = False
        print("✅ Book returned successfully!")

# Function to display all books
def display_books():
    if not library:
        print("📂 No books in library.")
        return
    
    print("\n📚 Library Books:")
    for book_id, details in library.items():
        status = "Issued" if details["issued"] else "Available"
        print(f"ID: {book_id} | Title: {details['title']} | Status: {status}")

# Main menu function
def menu():
    while True:
        print("\n====== LIBRARY MENU ======")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Display Books")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            issue_book()
        elif choice == '3':
            return_book()
        elif choice == '4':
            display_books()
        elif choice == '5':
            print("📕 Exiting... Thank you!")
            break
        else:
            print("❌ Invalid choice! Please try again.")

# Run the program
menu()