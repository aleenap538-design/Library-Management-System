import books
import members
import transactions

def book_menu():
    while True:
        print("\n--- BOOK MENU ---")
        print("1. Add book")
        print("2. View all books")
        print("3. Search book")
        print("4. Delete book")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            isbn = input("ISBN: ").strip()
            copies = input("Copies: ").strip()
            if copies.isdigit():
                books.add_book(title, author, isbn, int(copies))
            else:
                print("Copies must be a number.")
        elif choice == "2":
            books.view_books()
        elif choice == "3":
            books.search_book(input("Search keyword: ").strip())
        elif choice == "4":
            book_id = input("Book ID: ").strip()
            if book_id.isdigit():
                books.delete_book(int(book_id))
            else:
                print("Enter a valid ID.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


def member_menu():
    while True:
        print("\n--- MEMBER MENU ---")
        print("1. Add member")
        print("2. View all members")
        print("3. Delete member")
        print("0. Back")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            phone = input("Phone: ").strip()
            members.add_member(name, email, phone)
        elif choice == "2":
            members.view_members()
        elif choice == "3":
            member_id = input("Member ID: ").strip()
            if member_id.isdigit():
                members.delete_member(int(member_id))
            else:
                print("Enter a valid ID.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
def transaction_menu():
    while True:
        print("\n--- ISSUE / RETURN MENU ---")
        print("1. Issue book")
        print("2. Return book")
        print("3. View issued books")
        print("4. View overdue books")
        print("0. Back")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            book_id = input("Book ID: ").strip()
            member_id = input("Member ID: ").strip()
            if book_id.isdigit() and member_id.isdigit():
                transactions.issue_book(int(book_id), int(member_id))
            else:
                print("IDs must be numbers.")
        elif choice == "2":
            txn_id = input("Transaction ID: ").strip()
            if txn_id.isdigit():
                transactions.return_book(int(txn_id))
            else:
                print("Enter a valid ID.")
        elif choice == "3":
            transactions.view_issued()
        elif choice == "4":
            transactions.view_overdue()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

def main_menu():
    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Books")
        print("2. Members")
        print("3. Issue / Return")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            book_menu()
        elif choice == "2":
            member_menu()
        elif choice == "3":
            transaction_menu()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
if __name__ == "__main__":
    main_menu()