import unittest
from src.library import Library
class TestLibrarySprint1(unittest.TestCase):
    def test_add_book_success(self):
        lib = Library()
        lib.add_book("101", "ABC", "XYZ")
        self.assertIn("101", lib.books)
    def test_duplicate_book_id(self):
        lib = Library()
        lib.add_book("101", "ABC", "XYZ")
        with self.assertRaises(ValueError):
            lib.add_book("101", "DEF", "UVW")
    def test_borrow_book_success(self):
        lib = Library()
        lib.add_book("101", "ABC", "XYZ")
        lib.borrow_book("101")
        self.assertEqual(lib.books["101"]["status"], "borrowed")

    def test_borrow_non_existing_book(self):
        lib = Library()
        with self.assertRaises(ValueError):
            lib.borrow_book("999")

    def test_borrow_already_borrowed(self):
        lib = Library()
        lib.add_book("101", "ABC", "XYZ")
        lib.borrow_book("101")
        with self.assertRaises(ValueError):
            lib.borrow_book("101")

    def test_return_book_success(self):
        lib = Library()
        lib.add_book("101", "ABC", "XYZ")
        lib.borrow_book("101")
        lib.return_book("101")
        self.assertEqual(lib.books["101"]["status"], "available")

    def test_return_not_borrowed(self):
        lib = Library()
        lib.add_book("101", "ABC", "XYZ")
        with self.assertRaises(ValueError):
            lib.return_book("101")
    def generate_report(self):
        if not self.books:
            return "No books available"

        lines = ["Book ID | Title | Author | Status"]
        for book_id, info in self.books.items():
            line = f"{book_id} | {info['title']} | {info['author']} | {info['status']}"
            lines.append(line)

        return "\n".join(lines)
if __name__ == '__main__':
    unittest.main()

