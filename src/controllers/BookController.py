from models.Book import Book
from views.BookView import BookView

class BookController:
  def __init__(self, model, view):
    self.model = model
    self.view = view

  def getAuthor(self):
    self.view.displayAuthor(self.model)