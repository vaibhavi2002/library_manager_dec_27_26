from models import Book, DVD, LibraryItem, Magazine, Member


def main():
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Campus Science", 2, 14)
    dvd = DVD("Learning Python", 3, 95)

    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    try:
        alice.borrow(book)
        print("Alice borrowed:", book.describe())
    except ValueError as error:
        print("Could not borrow:", error)

    try:
        bob.borrow(book)
    except ValueError as error:
        print("Could not borrow:", error)

    try:
        bob.borrow(magazine)
        print("Bob borrowed:", magazine.describe())
        bob.borrow(dvd)
    except ValueError as error:
        print("Could not borrow:", error)

    try:
        fee = bob.return_item(dvd)
        print(f"Bob returned {dvd.title}; late fee: Rs {fee}")
    except ValueError as error:
        print("Could not return:", error)

    try:
        fee = alice.return_item(book, days_late=3)
        print(f"Alice returned {book.title}; late fee: Rs {fee}")
    except ValueError as error:
        print("Could not return:", error)

    items = [book, magazine, dvd]
    for item in items:
        print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

    print("Alice's borrowed titles:", alice.borrowed_titles())
    print("Book available:", book.is_available())

    try:
        print(book.__available)
    except AttributeError as error:
        print("Private availability cannot be accessed directly:", error)

    print("Total items created:", LibraryItem.total_items)


if __name__ == "__main__":
    main()