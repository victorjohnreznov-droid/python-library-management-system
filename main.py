from models.library import Library


library = Library()

while True:

    print("=" * 40)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("=" * 40)

    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Show All Books")
    print("6. Show All Members")
    print("7. Search Book")
    print("8. Exit")

    try:

        choice = int(input("\nEnter your choice: "))

        if choice == 1:

            print("\n----- Add New Book -----")

            title = input("Enter Book Title : ").strip()
            author = input("Enter Author : ").strip()
            isbn = input("Enter ISBN : ").strip()

            library.add_book(title, author, isbn)

        elif choice == 2:

            print("\n----- Register Member -----")

            member_id = input("Enter Member ID : ").strip()
            name = input("Enter Name : ").strip()

            try:
                age = int(input("Enter Age : "))
            except ValueError:
                print("Invalid age input.")
                input("\nPress Enter to continue...")
                continue

            library.register_member(member_id, name, age)

        elif choice == 3:

            print("\n------ Borrow Book ------")

            member_id = input("Enter Member ID : ").strip()
            isbn = input("Enter Book ISBN : ").strip()

            library.borrow_book(member_id, isbn)

        elif choice == 4:

            print("\n------ Return Book ------")

            member_id = input("Enter Member ID : ").strip()
            isbn = input("Enter Book ISBN : ").strip()

            library.return_book(member_id, isbn)

        elif choice == 5:

            library.show_books()

        elif choice == 6:

            library.show_members()

        elif choice == 7:

            print("\n------ Search Book ------")

            title = input("Enter Book Title : ").strip()

            library.search_book(title)

        elif choice == 8:

            print("\nThank you for using Library Management System.")
            print("Goodbye!")
            break

        else:

            print("Invalid menu choice.")

    except ValueError as e:
        print(f"Error: {e}")

    except Exception as e:
        print(f"Unexpected Error: {e}")

    input("\nPress Enter to continue...")
