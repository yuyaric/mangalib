class Book:
  def __init__(self, name, author, serialization, volume, chapters):
    self.name = name
    self.author = author
    self.serialization = serialization
    self.volume = volume
    self.chapters = chapters

  def getName(self):
    return self.name
  
  def getAuthor(self):
    return self.author
  
  def getSerialization(self):
    return self.serialization
  
  def getVolume(self):
    return self.volume
  
  def getChapters(self):
    return self.chapters
  
