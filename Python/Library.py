import json
import atexit

class Book:
    def __init__(self, title, author, isbn, is_borrowed=False):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = is_borrowed

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(data):
        return Book(**data)

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {status}"

class Member:
    def __init__(self, name, member_id, borrowed_books=None):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = borrowed_books if borrowed_books is not None else []

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(data):
        return Member(**data)

    def __str__(self):
        return f"{self.name} (ID: {self.member_id}), Borrowed: {len(self.borrowed_books)}"

class Library:
    def __init__(self, books_file='books.json', members_file='members.json'):
        self.books_file = books_file
        self.members_file = members_file
        self.books = self.load_data(self.books_file, Book.from_dict)
        self.members = self.load_data(self.members_file, Member.from_dict)
        atexit.register(self.save_all_data)

    def load_data(self, filename, from_dict_method):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                return [from_dict_method(item) for item in data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_data(self, filename, data):
        with open(filename, 'w') as f:
            json.dump([item.to_dict() for item in data], f, indent=4)

    def save_all_data(self):
        self.save_data(self.books_file, self.books)
        self.save_data(self.members_file, self.members)
        print("Library data saved.")

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def find_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def find_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None

    def borrow_book(self, isbn, member_id):
        book = self.find_book(isbn)
        if not book:
            return "Error: Book not found."

        if book.is_borrowed:
            return "Error: Book is already borrowed."

        member = self.find_member(member_id)
        if not member:
            return "Error: Member not found."

        if len(member.borrowed_books) >= 3:
            return "Error: Member has reached the borrowing limit of 3 books."

        book.is_borrowed = True
        member.borrowed_books.append(isbn)
        return f"{member.name} borrowed {book.title}."

    def return_book(self, isbn, member_id):
        book = self.find_book(isbn)
        if not book:
            return "Error: Book not found."

        if not book.is_borrowed:
            return "Error: Book was not borrowed."

        member = self.find_member(member_id)
        if not member:
            return "Error: Member not found."
            
        if isbn not in member.borrowed_books:
            return f"Error: {member.name} did not borrow this book."

        book.is_borrowed = False
        member.borrowed_books.remove(isbn)
        return f"{book.title} has been returned by {member.name}."

    def list_books(self):
        if not self.books:
            print("No books in the library.")
            return
        for book in self.books:
            print(book)
    def list_available_books(self):
        available_books = [book for book in self.books if not book.is_borrowed]
        if not available_books:
            print("No available books in the library.")
            return
        for book in available_books:
            print(book)
    def list_borrowed_books(self):
        borrowed_books = [book for book in self.books if book.is_borrowed]
        if not borrowed_books:
            print("No borrowed books in the library.")
            return
        for book in borrowed_books:
            print(book)

    def list_members(self):
        if not self.members:
            print("No members in the library.")
            return
        for member in self.members:
            print(f"{member.name} (ID: {member.member_id})")
            if member.borrowed_books:
                print("Borrowed Books:")
                for isbn in member.borrowed_books:
                    book = self.find_book(isbn)
                    if book:
                        print(f"    - {book.title}(ISBN: {book.isbn})")
            else:
                print("No books borrowed.")
            print() # Adds a space for better readability

if __name__ == "__main__":
    library = Library()

    # This part is for one-time setup if the files are empty.
    # After the first run, data is loaded from JSON.
    if not library.books and not library.members:
        print("First time setup: Adding initial books and members.")
        library.add_book(Book("Koding Next E-Book", "Dio", "1234567890"))
        library.add_member(Member("Dio", "M001"))
        

    def print_menu():
        print("\n--- Library Menu ---")
        print("1.Add a new book")
        print("2.Add a new member")
        print("3.Borrow a book")
        print("4.Return a book")
        print("5.List all books")
        print("6.List all members")
        print("7.Exit")
        print("--------------------")

    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            isbn = input("Enter book ISBN: ")
            if library.find_book(isbn):
                print("Error: A book with this ISBN already exists.")
            else:
                library.add_book(Book(title, author, isbn))
                print(f"Book '{title}' added successfully.")
        
        elif choice == '2':
            name = input("Enter member name: ")
            member_id = input("Enter member ID: ")
            if library.find_member(member_id):
                print("Error: A member with this ID already exists.")
            else:
                library.add_member(Member(name, member_id))
                print(f"Member '{name}' added successfully.")

        elif choice == '3':
            print("List of available books:")
            library.list_available_books()

            isbn = input("Enter the ISBN of the book to borrow: ")
            member_id = input("Enter your member ID: ")
            print(library.borrow_book(isbn, member_id))

        elif choice == '4':
            print("List of borrowed books:")
            library.list_borrowed_books()
            isbn = input("Enter the ISBN of the book to return: ")
            member_id = input("Enter your member ID: ")
            print(library.return_book(isbn, member_id))

        elif choice == '5':
            print("\n--- All Books ---")
            library.list_books()
            print("-----------------")

        elif choice == '6':
            print("\n--- All Members ---")
            library.list_members()
            print("-------------------")

        elif choice == '7':
            print("Exiting program.")
            break 

        else:
            print("Invalid choice. Please enter a number between 1 and 7.")