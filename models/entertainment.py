import py_serializable

@py_serializable.serializable_class
class Entertainment:
  def __init__(self, *, title: str, genre: str, releaseYear: str, duration: str, rating: str) -> None:
    self._title = title
    self._genre = genre
    self._releaseYear = releaseYear
    self._duration = duration
    self._rating = rating
    

  @property
  def title(self) -> str:
    return self._title
  
  @property
  def genre(self) -> str:
    return self._genre
  
  @property
  def releaseYear(self) -> str:
    return self._releaseYear
  
  @property
  def duration(self) -> str:
    return self._duration
  
  @property
  def rating(self) -> str:
    return self._rating
  
  