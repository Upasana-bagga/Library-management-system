from utils import library_data

def add_book():
    book_name = input("Enter Book Name: ").upper()
    qty = int(input("Enter Quantity: "))

    if book_name in library_data["available_books"]:
        library_data["available_books"][book_name] += qty
    else:
        library_data["available_books"][book_name] = qty

    print(f"\n✅ {qty} Book(s) Added: {book_name}")