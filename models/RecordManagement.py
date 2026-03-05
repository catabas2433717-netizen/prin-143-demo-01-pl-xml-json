import py_serializable

@py_serializable.serializable_class
class recordmanagement:
  def __init__(self, *, studentID: str, name: str, program: str, mail: str, enrollmentStatus: str) -> None:
    self._studentID = studentID
    self._name = name
    self._program = program
    self._mail = mail
    self._enrollmentStatus = enrollmentStatus
    

  @property
  def studentID(self) -> str:
    return self._studentID
  
  @property
  def name(self) -> str:
    return self._name
  
  @property
  def program(self) -> str:
    return self._program
  
  @property
  def mail(self) -> str:
    return self._mail
  
  @property
  def enrollmentStatus(self) -> str:
    return self._enrollmentStatus
  
  