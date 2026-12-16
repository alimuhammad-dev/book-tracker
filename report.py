import json
from decimal import Decimal
from pathlib import Path


BOOKS_FILE = Path(__file__).with_name("books.json")


def average_price(books):
    if not books:
        return Decimal("0")
    total = sum(Decimal(str(book["price"])) for book in books)
    return total / len(books)


def cheapest_book(books):
    return min(books, key=lambda book: book["price"], default=None)


def count_five_star_books(books):
    return sum(book["rating"] == 5 for book in books)


def category_summary(books):
    categories = {}
    for book in books:
        categories.setdefault(book["category"], []).append(book)
    return {
        category: (len(category_books), average_price(category_books))
        for category, category_books in sorted(categories.items())
    }


def main():
    try:
        with BOOKS_FILE.open(encoding="utf-8") as source:
            books = json.load(source, parse_float=Decimal)
    except FileNotFoundError:
        print("books.json is missing. Restore it or follow the collection steps in README.md.")
        return

    print(f"Books: {len(books)}")
    print(f"Average price: £{average_price(books):.2f}")
    cheapest = cheapest_book(books)
    if cheapest is not None:
        print(f"Cheapest book: {cheapest['title']} (£{cheapest['price']:.2f})")
    else:
        print("Cheapest book: no books available")
    print(f"5-star books: {count_five_star_books(books)}")
    print()
    for category, (count, average) in category_summary(books).items():
        print(f"{category}: {count} books, average price £{average:.2f}")


if __name__ == "__main__":
    main()
