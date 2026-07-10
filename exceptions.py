class OzZooError(Exception):
    """Base exception for OzZoo simulation."""


class InsufficientFundsError(OzZooError):
    """Raised when the zoo does not have enough money to buy something."""


class HabitatCapacityExceededError(OzZooError):
    """Raised when trying to exceed enclosure capacity."""


class IncompatibleSpeciesError(OzZooError):
    """Raised when trying to place an incompatible animal in an enclosure."""


class InsufficientFoodError(OzZooError):
    """Raised when there is not enough food to feed animals."""