import sqlite3
import Book

class BookRepository:
  def addBook(self, book):
    return
  
  def getBookById(self, ID):
    connection = sqlite3.connect('mangalib.db')
    cursor = connection.cursor()
    commandGetBookById = f"SELECT * FROM Books WHERE ID = {ID}"
    commandGetSerializationById = f"""
      SELET * From Serializations 
      WHERE ID = (
      SELECT SerializationID FROM Books
      WHERE ID = {ID}
      )
      """
    cursor.execute(commandGetBookById)
    bookRow = cursor.fetchone()
    cursor.execute(commandGetSerializationById)
    serializationRow = cursor.fetchone()
    return Book(bookRow[1], bookRow[2], serializationRow[1], bookRow[4], bookRow[5])
  
  def updateBook(self, book):
    return
  
  def deleteBook(self, ID: int):
    return
  
testRep = BookRepository()
testBook = testRep.getBookById(1)
print(testBook.name)