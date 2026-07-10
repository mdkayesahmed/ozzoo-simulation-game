from .bird import Bird


class Eagle(Bird):
    def __init__(self, name: str, is_adult: bool = True):
        super().__init__(name=name, species="Wedge-tailed Eagle", diet="carnivore", habitat="aviary", is_adult=is_adult)

    def eat(self, food_name: str) -> int:
        if food_name.lower() == "meat":
            self._change_hunger(-32)
            self._change_happiness(+5)
            return 32
        self._change_hunger(-6)
        return 6

    def make_sound(self) -> str:
        return "Screech!"

    def daily_tick(self, enclosure_cleanliness: int) -> None:
        super().daily_tick(enclosure_cleanliness)
        # Eagles get stressed if enclosure is dirty
        if enclosure_cleanliness < 35:
            self._change_happiness(-4)