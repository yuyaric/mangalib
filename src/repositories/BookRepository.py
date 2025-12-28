import sqlite3

from src.models.Book import Book
db = 'src/repositories/mangalib.db'

def get_book_by_id(book_id : int) -> Book:
  """
  Fetches book from the database by id.
  :param book_id: int
  :return: Book
  """
  assert type(book_id) == int, "Book ID must be an integer."
  try:
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    command_get_book_by_id = f"SELECT * FROM Books WHERE ID = {book_id}"
    command_get_serialization_by_id = f"""
      SELECT * From Serializations 
      WHERE ID = (
      SELECT SerializationID FROM Books
      WHERE ID = {book_id}
      )
      """
    cursor.execute(command_get_book_by_id)
    book_row = cursor.fetchone()
    cursor.execute(command_get_serialization_by_id)
    serialization_row = cursor.fetchone()
    connection.close()
    return Book(book_row[1], book_row[2], book_row[3], serialization_row[1], book_row[5], book_row[6])
  except:
    raise Exception(f"Error getting book with the id {book_id}")

def update_book_serialization(serialization_id : int, book_id : int):
  """
  Updates the serialization of a book based on its id.
  :param serialization_id: int
  :param book_id: int
  :return: None
  """
  assert type(serialization_id) == int, "Serialization ID must be an integer."
  assert type(book_id) == int, "Book ID must be an integer"
  try:
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    command_update_book_serialization = f"""
    UPDATE Books
    SET SerializationID = {serialization_id}
    WHERE ID = {book_id}
    """
    cursor.execute(command_update_book_serialization)
    connection.commit()
    connection.close()
  except:
    raise Exception(f"Error updating serialization id for the book id {book_id}")

def update_same_title_serialization(serialization_id : int, old_serialization_id : int):
  """
  Updates the serialization ID of all books with the same title.
  :param serialization_id:
  :param old_serialization_id:
  :return:
  """
  assert type(serialization_id) == int, "New Serialization ID must be an integer."
  assert type(old_serialization_id) == int, "Current Serialization ID must be an integer."
  try:
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    command_update_book_serialization = f"""
    UPDATE Books
    SET SerializationID = {serialization_id}
    WHERE SerializationID = {old_serialization_id}
    """
    cursor.execute(command_update_book_serialization)
    connection.close()
  except:
    raise Exception(f"Error updating serialization with the id {old_serialization_id} to id {serialization_id}")

def delete_book(book_id: int):
  """
  Deletes a book from the database based on its id.
  :param book_id: int
  """
  assert type(book_id) == int, "Book ID must be an integer."
  try:
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    command_delete_book = f"""
    DELETE FROM Books
    WHERE ID = {book_id}
    """
    cursor.execute(command_delete_book)
    connection.commit()
    cursor.close()
  except:
    raise Exception(f"Error deleting book with the id {book_id}")

def delete_same_title_books(title : str):
  """
  Deletes all books with the same title
  :param title: str
  """
  assert type(title) == str, "Title of the book must be a string"

  try:
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    command_delete_same_title_books = f"""
    DELETE FROM Books
    WHERE title = {title}
    """
    cursor.execute(command_delete_same_title_books)
    connection.commit()
    connection.close()
  except:
    raise Exception(f"Error deleting all books with the title {title}")

def add_book(book_id : int, title : str, author : str, isbn : str, volume : int, chapters : int, serialization_id : int):
  """
  Adds a book to the database.
  :param book_id: int
  :param title: str
  :param author: str
  :param isbn: str
  :param volume: int
  :param chapters: int
  :param serialization_id: int
  :return:
  """
  assert type(book_id) == int, "ID must be an integer."
  assert type(title) == str, "Title must be a string."
  assert type(author) == str, "Author must be a string."
  assert type(isbn) == str, "ISBN must be a string."
  assert type(volume) == int, "Volume must be an integer."
  assert type(chapters) == int, "Chapters must be an integer."
  assert type(serialization_id) == int, "Serialization ID must be an integer."
  assert book_id > 0, "ID must be greater than 0."
  assert volume > 0, "Volume must be greater than 0."
  assert serialization_id > 0, "Serialization ID must be greater than 0."

  try:
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    command_add_book = f"""INSERT INTO Books(
    VALUES({book_id}, {title}, {author}, {isbn}, {volume}, {chapters}, {serialization_id})
    """
    cursor.execute(command_add_book)
    connection.close()
  except:
    raise Exception("Error adding book to the database.")

def get_author(book_id : int) -> str:
  """
  Returns the author of a book based on its id.
  :param book_id: int
  :return: string
  """
  try:
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    command_get_author = f"""
    SELECT Author
    FROM Books
    WHERE ID = {book_id}
    """
    cursor.execute(command_get_author)
    row = cursor.fetchone()
    connection.close()
    return row[0]
  except:
    raise Exception("Author not found.")