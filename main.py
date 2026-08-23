books = {
    "Harry Potter": True,
    "The Hobbit": True,
    "The Alchemist": True,
    "Sherlock Holmes": True,
    "Pride and Prejudice": True
}


def show_books():
    print("\n--- Library Books ---")

    for book, available in books.items():
        if available:
            print(f"📖 {book} - Available")
        else:
            print(f"📕 {book} - Borrowed")


def borrow_book():
    book = input("\nEnter the book you want to borrow: ")

    if book in books:
        if books[book]:
            books[book] = False
            print("You borrowed the book successfully!")
        else:
            print("Sorry, this book is already borrowed.")
    else:
        print("Book not found.")


def return_book():
    book = input("\nEnter the book you want to return: ")

    if book in books:
        if not books[book]:
            books[book] = True
            print("Book returned successfully!")
        else:
            print("This book was not borrowed.")
    else:
        print("Book not found.")


while True:
    print("\n===== LIBRARY SYSTEM =====")
    print("1. Show Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_books()

    elif choice == "2":
        borrow_book()

    elif choice == "3":
        return_book()

    elif choice == "4":
        print("Thank you for using the library system!")
        break

    else:
        print("Invalid choice!")
