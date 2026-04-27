from add_book import add_book
from show_books import show_books
from issue_book import issue_book
from return_book import return_book
from show_issued_books import show_issued_books

def library():
    while True:
        print("📚 LIBRARY MANAGEMENT SYSTEM"   )
        
        print("1. Add Book")
        print("2. Show Available Books")
        print("3. Issue Book")
        print("4. Show Issued Books")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_book()
        elif choice == "2":
            show_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            show_issued_books()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("\n✅ Thank you for using Library System!")
            break
        else:
            print("\n❌ Invalid Choice! Please enter 1-6 only.")

library()