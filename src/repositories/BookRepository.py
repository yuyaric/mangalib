from src.models.Book import Book
from src.db.script import cursor as c

def get_book_by_id(book_id : int) -> Book:
  cursor = c()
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
  return Book(book_row[1], book_row[2], book_row[3], serialization_row[1], book_row[5], book_row[6])

def update_book_serialization(serialization_id : int, book_id : int):
  cursor = c()
  command_update_book_serialization = f"""
  UPDATE Books
  SET SerializationID = {serialization_id}
  WHERE ID = {book_id}
  """
  cursor.execute(command_update_book_serialization)

def update_same_title_serialization(serialization_id : int, old_serialization_id : int):
  cursor = c()
  command_update_book_serialization = f"""
  UPDATE Books
  SET SerializationID = {serialization_id}
  WHERE SerializationID = {old_serialization_id}
  """
  cursor.execute(command_update_book_serialization)

def delete_book(book_id: int):
  cursor = c()
  command_delete_book = f"""
  DELETE FROM Books
  WHERE ID = {book_id}
  """
  cursor.execute(command_delete_book)

def delete_same_title_books(name : str):
  cursor = c()
  command_delete_same_title_books = f"""
  DELETE FROM Books
  WHERE name = {name}
  """
  cursor.execute(command_delete_same_title_books)

def add_book(book_id : int, name : str, author : str, isbn : str, volume : int, chapters : int, serialization_id : int):
  cursor = c()
  command_add_book = f"""INSERT INTO Books(
  VALUES({book_id}, {name}, {author}, {isbn}, {volume}, {chapters}, {serialization_id})
  """
  cursor.execute(command_add_book)
