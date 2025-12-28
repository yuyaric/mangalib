from src.views.BookView import display_author
from src.repositories.BookRepository import get_author

def author(book_id):
  '''
  Processes the request to fetch the author of a book given the book id.
  :param book_id: int
  :return: None
  '''
  assert type(book_id) == int and book_id > 0, "Book ID must be an integer and greater than 0."

  book_author = get_author(book_id)
  if book_author != '':
    display_author(book_author)
  else:
    raise Exception(f"Error fetching author with book id: {book_id}")

