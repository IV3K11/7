class Book:
    def __init__(self, title, author, pages, read_pages=0) -> None:
        self.title = title
        self.author = author
        self.pages = pages
        self.read_pages = read_pages

    def display_info(self):
        print(f"The book is called {self.title}, written by {self.author}.\nIt has {self.pages} pages, of which {self.read_pages} have been read.")

    def read(self, pages):
        if pages <= 0:
            return

        self.read_pages += pages

        if self.read_pages > self.pages:
            self.read_pages = self.pages

    def remaining_pages(self):
        remaining = self.pages - self.read_pages
        print("Remaining pages: {remaining}")


book = Book("Secret of Secrets", "Dan Brown", 654)

book.display_info()

book.read(325)

book.display_info()

book.remaining_pages()