from .animal_base import Animal


class Bird(Animal):
    """Base class for birds."""

    def daily_tick(self, enclosure_cleanliness: int) -> None:
        self._change_hunger(+8)

        # Birds respond strongly to cleanliness (aviary hygiene)
        if enclosure_cleanliness < 50:
            self._change_happiness(-10)
        else:
            self._change_happiness(+3)

        if self.hunger > 70:
            self._change_health(-7)