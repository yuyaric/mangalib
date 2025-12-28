class Book:
  def __init__(self, title, author, isbn, serialization, volume, chapters):
    self.title = title
    self.author = author
    self.isbn = isbn
    self.serialization = serialization
    self.volume = volume
    self.chapters = chapters

  def get_name(self):
    return self.title
  
  def get_author(self):
    return self.author

  def get_isbn(self):
    return self.isbn

  def get_serialization(self):
    return self.serialization
  
  def get_volume(self):
    return self.volume
  
  def get_chapters(self):
    return self.chapters
  
