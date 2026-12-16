from decimal import Decimal

from report import average_price, category_summary, cheapest_book, count_five_star_books


BOOKS = [
    {"title": "Island Notes", "category": "Travel", "price": 12.5, "rating": 5, "in_stock": True},
    {"title": "Train Routes", "category": "Travel", "price": 17.5, "rating": 4, "in_stock": False},
    {"title": "The Locked Room", "category": "Mystery", "price": 9, "rating": 3, "in_stock": True},
]


def test_average_price():
    assert average_price(BOOKS) == Decimal("13")


def test_cheapest_book():
    assert cheapest_book(BOOKS)["title"] == "The Locked Room"


def test_count_five_star_books():
    assert count_five_star_books(BOOKS) == 1


def test_no_five_star_books():
    assert count_five_star_books(BOOKS[1:]) == 0


def test_category_summary():
    assert category_summary(BOOKS) == {
        "Mystery": (1, Decimal("9")),
        "Travel": (2, Decimal("15")),
    }
