from .mammal import Mammal


class Marsupial(Mammal):
    """Second-level inheritance: Mammal -> Marsupial."""

    def daily_tick(self, enclosure_cleanliness: int) -> None:
        # Marsupials are a bit sensitive to dirty conditions:
        super().daily_tick(enclosure_cleanliness)
        if enclosure_cleanliness < 30:
            self._change_health(-3)