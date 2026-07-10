from animals.koala import Koala
from animals.kangaroo import Kangaroo
from animals.eagle import Eagle


class AnimalFactory:
    """Factory Pattern: centralizes creation of animal objects."""

    @staticmethod
    def create(animal_type: str, name: str, is_adult: bool = True):
        key = animal_type.strip().lower()
        if key == "koala":
            return Koala(name, is_adult=is_adult)
        if key == "kangaroo":
            return Kangaroo(name, is_adult=is_adult)
        if key in ("eagle", "wedge-tailed eagle", "wedge-tailed"):
            return Eagle(name, is_adult=is_adult)
        raise ValueError(f"Unknown animal type: {animal_type}")

    @staticmethod
    def create_baby(species: str, is_adult: bool = False):
        # Species comes from existing animals
        key = species.strip().lower()
        if key == "koala":
            return Koala(name="Baby Koala", is_adult=is_adult)
        if key == "kangaroo":
            return Kangaroo(name="Baby Kangaroo", is_adult=is_adult)
        if "eagle" in key:
            return Eagle(name="Baby Eagle", is_adult=is_adult)
        raise ValueError(f"Cannot create baby for species: {species}")