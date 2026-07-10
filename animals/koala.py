from .marsupial import Marsupial


class Koala(Marsupial):
    def __init__(self, name: str, is_adult: bool = True):
        super().__init__(name=name, species="Koala", diet="herbivore", habitat="forest", is_adult=is_adult)

    def eat(self, food_name: str) -> int:
        # Koalas only benefit from eucalyptus
        if food_name.lower() == "eucalyptus":
            self._change_hunger(-35)
            self._change_happiness(+6)
            return 35
        # Wrong food: tiny effect
        self._change_hunger(-5)
        self._change_happiness(-2)
        return 5

    def make_sound(self) -> str:
        return "Grunt!"

    def daily_tick(self, enclosure_cleanliness: int) -> None:
        super().daily_tick(enclosure_cleanliness)
        # Koalas are sleepy; if not too hungry they stay calmer
        if self.hunger < 40:
            self._change_happiness(+2)