import py_serializable

@py_serializable.serializable_class
class BankingFinancialRecords:
  def __init__(self, *, transactionID: str, accountNumber: str, transactionType: str, amount: str, date: str, status: str) -> None:
    self._transactionID = transactionID
    self._accountNumber = accountNumber
    self._transactionType = transactionType
    self._amount = amount
    self._date = date
    self._status = status
    

  @property
  def transactionID(self) -> str:
    return self._transactionID
  
  @property
  def accountNumber(self) -> str:
    return self._accountNumber
  
  @property
  def transactionType(self) -> str:
    return self._transactionType
  
  @property
  def amount(self) -> str:
    return self._amount
  
  @property
  def date(self) -> str:
    return self._date
  
  @property
  def status(self) -> str:
    return self._status
  
  