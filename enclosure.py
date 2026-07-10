from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List, Optional

from exceptions import HabitatCapacityExceededError, IncompatibleSpeciesError
from animals.animal_base import Animal


class ICleanable(ABC):
    """Interface-like contract: any cleanable entity must implement clean()."""

    @abstractmethod
    def clean(self) -> None:
        """Perform a cleaning action."""


class Enclosure(ICleanable):
    """
    Holds animals and manages habitat rules, cleanliness, and breeding.

    Attributes:
        habitat_type: "forest", "grassland", "aviary"
        cleanliness: 0..100
    """

    def __init__(self, name: str, habitat_type: str, capacity: int):
        self.name = name
        self.habitat_type = habitat_type
        self.capacity = capacity

        self._animals: List[Animal] = []
        self._cleanliness = 75

    @property
    def cleanliness(self) -> int:
        return self._cleanliness

    def animals(self) -> List[Animal]:
        return list(self._animals)

    def add_animal(self, animal: Animal) -> None:
        if len(self._animals) >= self.capacity:
            raise HabitatCapacityExceededError(f"Enclosure '{self.name}' is full.")

        if animal.habitat != self.habitat_type:
            raise IncompatibleSpeciesError(
                f"{animal.species} requires habitat '{animal.habitat}', not '{self.habitat_type}'."
            )

        self._animals.append(animal)

    def remove_dead(self) -> int:
        before = len(self._animals)
        self._animals = [a for a in self._animals if a.is_alive()]
        return before - len(self._animals)

    def clean(self) -> None:
        # Cleaning improves hygiene (cap at 100)
        self._cleanliness = min(100, self._cleanliness + 30)

    def daily_tick(self) -> None:
        # Enclosure gets dirtier daily
        self._cleanliness = max(0, self._cleanliness - 12)

        # Update all animals with current cleanliness
        for a in self._animals:
            a.daily_tick(self._cleanliness)

    def average_health(self) -> float:
        alive = [a for a in self._animals if a.is_alive()]
        if not alive:
            return 0.0
        return sum(a.health for a in alive) / len(alive)

    def try_breeding(self, baby_creator) -> Optional[Animal]:
        """
        Basic breeding:
        - Need 2 adult animals of same species
        - Both health >= 80 and happiness >= 70
        - Enclosure must have space
        Returns newborn Animal or None.
        """
        adults = [a for a in self._animals if a.is_alive() and a.is_adult]
        if len(adults) < 2:
            return None

        # Find any matching pair
        for i in range(len(adults)):
            for j in range(i + 1, len(adults)):
                a1, a2 = adults[i], adults[j]
                if a1.species != a2.species:
                    continue
                if a1.health >= 80 and a2.health >= 80 and a1.happiness >= 70 and a2.happiness >= 70:
                    if len(self._animals) >= self.capacity:
                        return None
                    # Create baby of same type
                    baby = baby_creator(a1.species, is_adult=False)
                    self._animals.append(baby)
                    return baby
        return None