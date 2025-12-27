from models.Book import Book

class BookView:
  def displayAuthor(self, book):
    print(f"Author {book.author}")