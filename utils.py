import datetime

library_data = {
    "available_books": {},   # {"PYTHON": 5}
    "issued_books": []       # list of issued records
}

def today_date():
    return datetime.date.today()