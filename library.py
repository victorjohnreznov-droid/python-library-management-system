from models.book import Book
from models.member import Member
 

class Library:

    def __init__(self):
        self.books = []
        self.members = []

        from models.book import Book
from models.member import Member


class Library:

    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, title, author, isbn):

        if not title.strip():
            raise ValueError("Book title cannot be empty.")

        if not author.strip():
            raise ValueError("Author name cannot be empty.")

        for book in self.books:
            if book.isbn == isbn:
                raise ValueError("ISBN already exists.")

        new_book = Book(title, author, isbn)
        self.books.append(new_book)

        print("Book added successfully!")

    def register_member(self, member_id, name, age):

        if age <= 0:
            raise ValueError("Age must be greater than 0.")

        for member in self.members:
            if member.member_id == member_id:
                raise ValueError("Member ID already exists.")

        new_member = Member(member_id, name, age)
        self.members.append(new_member)

        print("Member registered successfully!")

    def borrow_book(self, member_id, isbn):

        member = None
        book = None

        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        if member is None:
            print("Member not found.")
            return

        for b in self.books:
            if b.isbn == isbn:
                book = b
                break

        if book is None:
            print("Book not found.")
            return

        if not book.available:
            print("Sorry! This book is currently unavailable.")
            return

        if book in member.borrowed_books:
            print("Member already borrowed this book.")
            return

        member.borrow_book(book)
        book.available = False

        print("Book borrowed successfully.")

    def return_book(self, member_id, isbn):

        member = None
        book = None

        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        if member is None:
            print("Member not found.")
            return

        for b in self.books:
            if b.isbn == isbn:
                book = b
                break

        if book is None:
            print("Book not found.")
            return

        if book not in member.borrowed_books:
            print("This member did not borrow this book.")
            return

        member.return_book(book)
        book.available = True

        print("Book returned successfully.")

    def show_books(self):

        if not self.books:
            print("No books available.")
            return

        print("------------- BOOK LIST -------------")

        for book in self.books:
            book.display_book()
            print("-" * 37)

    def show_members(self):

        if not self.members:
            print("No members registered.")
            return

        print("----------- MEMBER LIST ------------")

        for member in self.members:
            member.display_info()
            print("-" * 36)

    def search_book(self, title):

        for book in self.books:

            if book.title.lower() == title.lower():

                print("Book Found!")
                book.display_book()
                return

        print("Book not found.")