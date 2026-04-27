from utils import library_data

def show_books():
    books = library_data["available_books"]

    print("\n AVAILABLE BOOKS ")

    if len(books) == 0:
        print("❌ No books available")
    else:
        for book, qty in books.items():
            print(f"{book} --> {qty}")