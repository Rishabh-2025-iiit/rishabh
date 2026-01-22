class Library:
    def __init__(self):
        self.books = {}  # book_id -> {title, author, status}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            raise ValueError("Duplicate BookID")
        self.books[book_id] = {
            "title": title,
            "author": author,
            "status": "available"
        }
    def borrow_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book not found")
        if self.books[book_id]["status"] == "borrowed":
            raise ValueError("Book already borrowed")
        self.books[book_id]["status"] = "borrowed"

    def return_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book not found")
        if self.books[book_id]["status"] == "available":
            raise ValueError("Book was not borrowed")
        self.books[book_id]["status"] = "available"
