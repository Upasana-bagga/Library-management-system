from utils import library_data
import datetime

def calculate_fine(extra_days):
    fine = 0

    for day in range(1, extra_days + 1):
        week = (day - 1) // 7 + 1

        rate = 10
        for i in range(2, week + 1):
            rate *= i

        fine += rate

    return fine


def return_book():
    print("\n========== RETURN BOOK ==========")

    student_name = input("Enter Student Name: ").title()
    book_name = input("Enter Book Name: ").upper()

    found = False

    for record in library_data["issued_books"]:
        if record["student"] == student_name and record["book"] == book_name:

            found = True

            issue_date = datetime.datetime.strptime(record["issue_date"], "%Y-%m-%d").date()
            today = datetime.date.today()

            total_days = (today - issue_date).days
            allowed_days = record["days_allowed"]

            if total_days <= allowed_days:
                print("\n✅ Book Returned On Time!")
                print("Fine: 0 Rs")
            else:
                extra_days = total_days - allowed_days
                fine = calculate_fine(extra_days)

                print("\n⚠️ Late Return!")
                print(f"Extra Days: {extra_days}")
                print(f"Fine: {fine} Rs")

            library_data["issued_books"].remove(record)

            if book_name in library_data["available_books"]:
                library_data["available_books"][book_name] += 1
            else:
                library_data["available_books"][book_name] = 1

            print("\n✅ Book Returned Successfully!")
            break

    if not found:
        print("\n❌ No record found for this student and book!")