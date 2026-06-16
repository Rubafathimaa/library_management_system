from datetime import date, timedelta
library = {}

print("========== LIBRARY MANAGEMENT SYSTEM ==========")
print("[1] Add Book")
print("[2] Issue Book")
print("[3] Return Book")
print("[4] View Books")
print("[5] Search Book")
print("[6] Book History")
print("[7] Exit")
print("==============================================")

while True:
    option = int(input("Enter your option: "))

    if option == 1:
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")

        library[book_id] = {
            "title": title,
            "status": "Available",
            "student_id": None,
            "student_name": None,
            "issue_date": None,
            "return_date": None,
            "history": []
        }

        print("Book Added Successfully")

    elif option == 2:
        book_id = int(input("Enter Book ID: "))

        if book_id in library:

            if library[book_id]["status"] == "Available":

                student_id = int(input("Enter Student ID: "))
                student_name = input("Enter Student Name: ")

                issue_date = date.today()
                due_date = issue_date + timedelta(days=7)

                library[book_id]["status"] = "Issued"
                library[book_id]["student_id"] = student_id
                library[book_id]["student_name"] = student_name
                library[book_id]["issue_date"] = issue_date
                library[book_id]["return_date"] = due_date

                library[book_id]["history"].append(f"Issued to {student_name} (Student ID: {student_id}) on {issue_date}" )


                print("Book Issued Successfully")
                print("Issue Date :", issue_date)
                print("Return Date :", due_date)

            else:
                print("Book Already Issued")

        else:
            print("Book ID Not Found")

    elif option == 3:
        book_id = int(input("Enter Book ID: "))

        if book_id in library:

            if library[book_id]["status"] == "Issued":

                library[book_id]["history"].append(f"Returned by {library[book_id]['student_name']} on {date.today()}" )
                
                print("Book Returned Successfully")
                print("Returned On :", date.today())

                library[book_id]["status"] = "Available"
                library[book_id]["student_id"] = None
                library[book_id]["student_name"] = None
                library[book_id]["issue_date"] = None
                library[book_id]["return_date"] = None

            else:
                print("Book is already available")

        else:
            print("Book ID Not Found")

    elif option == 4:

        print("========== BOOK DETAILS ==========")

        if len(library) == 0:
            print("No Books Available")

        for book_id in library:

            print("Book ID :", book_id)
            print("Title :", library[book_id]["title"])
            print("Status :", library[book_id]["status"])

            if library[book_id]["student_name"] is not None:
                print("Student ID :", library[book_id]["student_id"])
                print("Student Name :", library[book_id]["student_name"])
                print("Issue Date :", library[book_id]["issue_date"])
                print("Return Date :", library[book_id]["return_date"])

            print("--------------------------------")

    elif option == 5:

        search_title = input("Enter Book Title to Search: ").lower()

        found = False

        for book_id in library:

            if library[book_id]["title"].lower() == search_title:

                print("Book Found")
                print("Book ID :", book_id)
                print("Title :", library[book_id]["title"])
                print("Status :", library[book_id]["status"])

                if library[book_id]["status"] == "Issued":
                    print("Student ID :", library[book_id]["student_id"])
                    print("Student Name :", library[book_id]["student_name"])
                    print("Issue Date :", library[book_id]["issue_date"])
                    print("Return Date :", library[book_id]["return_date"])

                found = True

        if not found:
            print("Book Not Found")

    elif option == 6:

        book_id = int(input("Enter Book ID: "))

        if book_id in library:

            print("========== BOOK HISTORY ==========")
            print("Book ID :", book_id)
            print("Title :", library[book_id]["title"])

            if len(library[book_id]["history"]) == 0:
                print("No History Available")
            else:
                for item in library[book_id]["history"]:
                    print(item)

        else:
            print("Book ID Not Found")

    elif option == 7:
        print("Thank You!")
        break
    else:
        print("Invalid Option")
