from __future__ import annotations
from abc import ABC, abstractmethod


class Animal(ABC):
    """
    Abstract base class for all animals in the zoo.

    Encapsulation:
        - __health is private (name-mangled)
        - _hunger, _happiness are protected

    State values are 0..100.
    """

    def __init__(self, name: str, species: str, diet: str, habitat: str, is_adult: bool = True):
        self.name = name
        self.species = species
        self.diet = diet            # e.g., "herbivore", "carnivore"
        self.habitat = habitat      # e.g., "forest", "grassland", "aviary"
        self.is_adult = is_adult

        self.__health = 100
        self._hunger = 0
        self._happiness = 80

    # ---- Read-only accessors (encapsulation) ----
    @property
    def health(self) -> int:
        return self.__health

    @property
    def hunger(self) -> int:
        return self._hunger

    @property
    def happiness(self) -> int:
        return self._happiness

    def is_alive(self) -> bool:
        return self.__health > 0

    def _change_health(self, delta: int) -> None:
        self.__health = max(0, min(100, self.__health + delta))

    def _change_hunger(self, delta: int) -> None:
        self._hunger = max(0, min(100, self._hunger + delta))

    def _change_happiness(self, delta: int) -> None:
        self._happiness = max(0, min(100, self._happiness + delta))

    def welfare_summary(self) -> str:
        status = "ALIVE" if self.is_alive() else "DEAD"
        age = "Adult" if self.is_adult else "Baby"
        return (f"{self.name} ({self.species}, {age}) | "
                f"H:{self.health:3} Hu:{self.hunger:3} Ha:{self.happiness:3} | {status}")

    # ---- Polymorphic behaviours (must be implemented by subclasses) ----
    @abstractmethod
    def eat(self, food_name: str) -> int:
        """
        Feed the animal with a given food item name.

        Args:
            food_name: The name of the food, e.g., "eucalyptus", "grass", "meat".

        Returns:
            int: Amount of hunger reduced (0..100).
        """

    @abstractmethod
    def make_sound(self) -> str:
        """Returns the animal sound (species-specific)."""

    @abstractmethod
    def daily_tick(self, enclosure_cleanliness: int) -> None:
        """
        Update animal states at the end of each day.

        Args:
            enclosure_cleanliness: 0..100 cleanliness score of current enclosure.
        """