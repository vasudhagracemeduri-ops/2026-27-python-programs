class Library:
    def __init__(self):
        self.books = []

    # Add Book
    def add_book(self, book):
        self.books.append(book)
        print(book, "added successfully!")

    # Display Books
    def display_books(self):
        print("\nAvailable Books:")
        if self.books:
            for book in self.books:
                print("-", book)
        else:
            print("No books available")

    # Issue Book
    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "issued successfully!")
        else:
            print(book, "is not available")


# Creating Library object
lib = Library()

# Adding books
lib.add_book("Python Programming")
lib.add_book("Java Programming")
lib.add_book("C Programming")

# Displaying books
lib.display_books()

# Issuing a book
lib.issue_book("Python Programming")

# Displaying books after issuing
lib.display_books()
