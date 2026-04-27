books = []
def add_books(books):
    while True:
        book_name = input("Enter book name to add (or 'done' to finish): ")
        if book_name.lower() == 'done':
            break
        books.append(book_name)
        print(f"'{book_name}' added successfully!")

def show_books(books):
    if books:
        print("\n--- Available Books ---")
        for i in range(0, len(books)):
            print(f"{i + 1}. {books[i]}")
    else:
        print("No books available!")

def issue_books(books):
    if books:
        print("\n--- Books to Issue ---")
        for i, book in enumerate(books, 1):
            print(f"{i}. {book}")
            try:
                index = int(input("Enter book number to issue: ")) - 1
                if 0 <= index < len(books):
                    issued_book = books.pop(index)
                    print(f"'{issued_book}' issued successfully!")
                else:
                    print("Invalid book number!")
            except ValueError:
                    print("Please enter a valid number!")
    else:
        print("No books available!")

def return_books(books):
    book_name = input("Enter book name to return: ")
    books.append(book_name)
    print(f"'{book_name}' returned successfully!")
    
def library():
    
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Books")
        print("2. Show Books")
        print("3. Issue Books")
        print("4. Return Book")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            add_books(books)    
        
        elif choice == "2":
            show_books(books)
        
        elif choice == "3":
            issue_books(books)
        
        elif choice == "4":
            return_books(books)
        
        elif choice == "5":
            print("Exiting Library Management System. Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-5.")


library()