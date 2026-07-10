from .animal_base import Animal


class Mammal(Animal):
    """Base class for mammals. Adds a small daily happiness recovery if conditions are good."""

    def daily_tick(self, enclosure_cleanliness: int) -> None:
        # Default mammal daily changes (subclasses can extend via super()).
        self._change_hunger(+10)

        # Dirty enclosure reduces happiness
        if enclosure_cleanliness < 40:
            self._change_happiness(-8)
        else:
            self._change_happiness(+2)

        # Hunger reduces happiness
        if self.hunger > 60:
            self._change_happiness(-6)

        # Health consequences
        if self.hunger > 85:
            self._change_health(-12)
        elif self.hunger > 70:
            self._change_health(-6)

        # If very happy and not starving, recover a bit
        if self.happiness > 80 and self.hunger < 50:
            self._change_health(+2)