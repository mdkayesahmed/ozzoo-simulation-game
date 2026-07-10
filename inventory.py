from dataclasses import dataclass


@dataclass
class Food:
    """Represents a food item in inventory."""
    name: str
    cost: int  # cost per unit


@dataclass
class Medicine:
    """Optional extension: medicine stock."""
    name: str
    cost: int


class Inventory:
    """Tracks food quantities (and optional medicine)."""

    def __init__(self):
        self._food_stock = {"eucalyptus": 0, "grass": 0, "meat": 0}
        self._food_prices = {
            "eucalyptus": Food("eucalyptus", 4),
            "grass": Food("grass", 2),
            "meat": Food("meat", 5),
        }
        self._medicine_stock = {"basic_med": 0}

    def list_food(self) -> dict:
        return dict(self._food_stock)

    def food_price(self, food_name: str) -> int:
        return self._food_prices[food_name].cost

    def add_food(self, food_name: str, qty: int) -> None:
        self._food_stock[food_name] += qty

    def has_food(self, food_name: str, qty: int) -> bool:
        return self._food_stock.get(food_name, 0) >= qty

    def use_food(self, food_name: str, qty: int) -> None:
        self._food_stock[food_name] -= qty