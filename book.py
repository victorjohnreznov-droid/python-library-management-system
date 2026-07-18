class Book:

    total_books = 0

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

        self.__available = True

        Book.total_books += 1

    @property
    def available(self):
        return self.__available

    @available.setter
    def available(self, value):
        self.__available = value

    def display_book(self):
        status = "Available" if self.available else "Borrowed"

        print(f"ISBN : {self.isbn}")
        print(f"Title : {self.title}")
        print(f"Author : {self.author}")
        print(f"Status : {status}")

    @classmethod
    def show_total_books(cls):
        print(f"Total Books : {cls.total_books}")

    @staticmethod
    def validate_isbn(isbn):
        return len(isbn.strip()) > 0