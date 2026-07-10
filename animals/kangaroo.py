from .marsupial import Marsupial


class Kangaroo(Marsupial):
    def __init__(self, name: str, is_adult: bool = True):
        super().__init__(name=name, species="Kangaroo", diet="herbivore", habitat="grassland", is_adult=is_adult)

    def eat(self, food_name: str) -> int:
        if food_name.lower() in ("grass", "plants"):
            self._change_hunger(-30)
            self._change_happiness(+4)
            return 30
        self._change_hunger(-8)
        return 8

    def make_sound(self) -> str:
        return "Chortle!"

    def daily_tick(self, enclosure_cleanliness: int) -> None:
        super().daily_tick(enclosure_cleanliness)
        # Kangaroos like space and movement; happiness drops if very hungry
        if self.hunger > 75:
            self._change_happiness(-3)