from __future__ import annotations
import random

from exceptions import InsufficientFundsError, InsufficientFoodError
from enclosure import Enclosure
from factory import AnimalFactory
from inventory import Inventory
from visitor import Visitor
from events import roll_random_event


class Zoo:
    """
    Main system class: holds enclosures, money, inventory, and day progression.
    """

    def __init__(self, name: str, starting_money: int = 200):
        self.name = name
        self.__money = starting_money
        self.ticket_price = 10
        self.day = 1

        self.inventory = Inventory()
        self.enclosures: list[Enclosure] = []

        # daily upkeep cost baseline
        self._base_upkeep = 8

    @property
    def money(self) -> int:
        return self.__money

    def _add_money(self, amount: int) -> None:
        self.__money += amount

    def _spend_money(self, amount: int) -> None:
        if self.__money < amount:
            raise InsufficientFundsError(f"Not enough funds. Need ${amount}, you have ${self.__money}.")
        self.__money -= amount

    # ---------- Build / Buy ----------
    def build_enclosure(self, name: str, habitat_type: str, capacity: int) -> None:
        cost = 50 + capacity * 5
        self._spend_money(cost)
        self.enclosures.append(Enclosure(name=name, habitat_type=habitat_type, capacity=capacity))

    def buy_food(self, food_name: str, qty: int) -> None:
        price = self.inventory.food_price(food_name)
        total = price * qty
        self._spend_money(total)
        self.inventory.add_food(food_name, qty)

    def buy_animal(self, enclosure_index: int, animal_type: str, animal_name: str) -> None:
        cost_map = {"koala": 60, "kangaroo": 55, "eagle": 70}
        key = animal_type.strip().lower()
        cost = cost_map.get(key, 60)
        self._spend_money(cost)

        animal = AnimalFactory.create(animal_type, animal_name, is_adult=True)
        self.enclosures[enclosure_index].add_animal(animal)

    # ---------- Actions ----------
    def feed_enclosure(self, enclosure_index: int) -> int:
        """
        Feeds animals in an enclosure.
        Uses one unit of appropriate food per animal.
        Returns number of animals successfully fed.
        """
        enclosure = self.enclosures[enclosure_index]
        fed_count = 0

        for a in enclosure.animals():
            if not a.is_alive():
                continue

            # decide required food by diet/species (simple mapping)
            if a.species.lower() == "koala":
                food = "eucalyptus"
            elif a.species.lower() == "kangaroo":
                food = "grass"
            else:
                food = "meat"

            if not self.inventory.has_food(food, 1):
                raise InsufficientFoodError(f"Not enough '{food}' to feed all animals.")

            self.inventory.use_food(food, 1)
            a.eat(food)
            fed_count += 1

        return fed_count

    def clean_enclosure(self, enclosure_index: int) -> None:
        self.enclosures[enclosure_index].clean()

    # ---------- Simulation ----------
    def _visitor_count(self) -> int:
        """
        Visitors depend on average animal health and cleanliness.
        Keep it simple but meaningful.
        """
        if not self.enclosures:
            return 0

        avg_health = self.average_health()
        avg_clean = self.average_cleanliness()

        # Ticket price affects demand
        price_factor = max(0.4, 1.2 - (self.ticket_price / 30))  # higher price -> fewer visitors
        base = (avg_health * 0.6 + avg_clean * 0.4) / 10  # scale down

        visitors = int(base * 10 * price_factor)
        return max(0, visitors)

    def average_health(self) -> float:
        animals = []
        for e in self.enclosures:
            animals.extend([a for a in e.animals() if a.is_alive()])
        if not animals:
            return 0.0
        return sum(a.health for a in animals) / len(animals)

    def average_cleanliness(self) -> float:
        if not self.enclosures:
            return 0.0
        return sum(e.cleanliness for e in self.enclosures) / len(self.enclosures)

    def advance_day(self) -> dict:
        """
        End-of-day tick:
        - Enclosures get dirty, animals update states
        - Remove dead animals
        - Breeding check
        - Visitors arrive, income + donations
        - Upkeep cost deducted
        - Random event chance
        """
        report = {"day": self.day, "births": [], "deaths": 0, "visitors": 0, "income": 0, "event": None}

        # 1) Tick all enclosures and animals
        for e in self.enclosures:
            e.daily_tick()

        # 2) Remove dead animals
        deaths = 0
        for e in self.enclosures:
            deaths += e.remove_dead()
        report["deaths"] = deaths

        # 3) Breeding
        for e in self.enclosures:
            baby = e.try_breeding(AnimalFactory.create_baby)
            if baby:
                report["births"].append(f"{baby.species} born in {e.name}!")

        # 4) Visitors + money
        visitors = self._visitor_count()
        report["visitors"] = visitors

        ticket_income = visitors * self.ticket_price
        self._add_money(ticket_income)

        # Donations (simple)
        donations = 0
        for _ in range(visitors):
            satisfaction = int((self.average_health() + self.average_cleanliness()) / 2)
            v = Visitor(satisfaction=satisfaction)
            donations += v.donation_amount()
        self._add_money(donations)

        report["income"] = ticket_income + donations

        # 5) Daily upkeep cost
        upkeep = self._base_upkeep + len(self.enclosures) * 4
        self._spend_money(upkeep)

        # 6) Random event
        ev = roll_random_event()
        if ev:
            report["event"] = ev.apply(self)

        # next day
        self.day += 1
        return report

    # ---------- Display helpers ----------
    def status_text(self) -> str:
        lines = []
        lines.append(f"=== {self.name} | Day {self.day} ===")
        lines.append(f"Money: ${self.money} | Ticket: ${self.ticket_price}")
        lines.append(f"Avg Health: {self.average_health():.1f} | Avg Cleanliness: {self.average_cleanliness():.1f}")
        lines.append(f"Food Stock: {self.inventory.list_food()}")
        lines.append("")

        if not self.enclosures:
            lines.append("No enclosures yet. Build one to start!")
            return "\n".join(lines)

        for idx, e in enumerate(self.enclosures):
            lines.append(f"[{idx}] Enclosure '{e.name}' ({e.habitat_type}) "
                         f"Cap: {len(e.animals())}/{e.capacity} Clean: {e.cleanliness}")
            for a in e.animals():
                lines.append("   - " + a.welfare_summary())
        return "\n".join(lines)