import py_serializable

@py_serializable.serializable_class
class GovernmentServices:
  def __init__(self, *, name: str, politicalParty: str, positionRunningFor: str, age: str, campaignSlogan: str, yearsOfExperience: str) -> None:
    self._name = name
    self._politicalParty = politicalParty
    self._positionRunningFor = positionRunningFor
    self._age = age
    self._campaignSlogan = campaignSlogan
    self._yearsOfExperience = yearsOfExperience
    

  @property
  def name(self) -> str:
    return self._name
  
  @property
  def politicalParty(self) -> str:
    return self._politicalParty
  
  @property
  def positionRunningFor(self) -> str:
    return self._positionRunningFor
  
  @property
  def age(self) -> str:
    return self._age
  
  @property
  def campaignSlogan(self) -> str:
    return self._campaignSlogan
  
  @property
  def yearsOfExperience(self) -> str:
    return self._yearsOfExperience
  

  
  