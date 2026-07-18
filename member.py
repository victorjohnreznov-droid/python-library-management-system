from models.person import Person

class Member(Person):

    total_members = 0

    def __init__(self, member_id, name, age):
        super().__init__(name, age)

        self.member_id = member_id
        self.borrowed_books = []

        Member.total_members += 1

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        self.borrowed_books.remove(book)

    def display_info(self):
        print(f"Member ID : {self.member_id}")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Borrowed Books : {len(self.borrowed_books)}")

    @classmethod
    def show_total_members(cls):
        print(f"Total Members : {cls.total_members}")