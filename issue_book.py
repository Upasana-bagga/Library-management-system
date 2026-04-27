from utils import library_data, today_date

def issue_book():
    print("\n ISSUE BOOK ")

    student_name = input("Enter Student Name: ").title()
    book_name = input("Enter Book Name: ").upper()
    days_allowed = int(input("Issue for how many days: "))

    if book_name in library_data["available_books"] and library_data["available_books"][book_name] > 0:

        library_data["available_books"][book_name] -= 1

        record = {
            "student": student_name,
            "book": book_name,
            "issue_date": str(today_date()),
            "days_allowed": days_allowed
        }

        library_data["issued_books"].append(record)

        print("\n✅ Book Issued Successfully!")
        print(f"👤 Student: {student_name}")
        print(f"📚 Book: {book_name}")
        print(f"📅 Issue Date: {record['issue_date']}")
        print(f"⏳ Allowed Days: {days_allowed}")

        print("\n⚠️ Fine Notice:")
        print("1st week late : 10 Rs/day")
        print("2nd week late : 20 Rs/day")
        print("3rd week late : 60 Rs/day")
        print("4th week late : 240 Rs/day and so on...")

    else:
        print("\n❌ Book Not Available!")