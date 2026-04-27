from utils import library_data

def show_issued_books():
    print("\nISSUED BOOKS ")

    if len(library_data["issued_books"]) == 0:
        print("❌ No books issued yet.")
    else:
        for record in library_data["issued_books"]:
            print(f"Student: {record['student']} | Book: {record['book']} | Date: {record['issue_date']} | Days: {record['days_allowed']}")