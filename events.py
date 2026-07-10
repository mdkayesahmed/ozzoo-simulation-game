import random


class Event:
    """Base event class."""
    name = "Generic Event"

    def apply(self, zoo) -> str:
        return "Nothing happened."


class HeatwaveEvent(Event):
    name = "Heatwave"

    def apply(self, zoo) -> str:
        # Heatwave decreases cleanliness and animal happiness slightly.
        for enc in zoo.enclosures:
            enc._cleanliness = max(0, enc._cleanliness - 10)  # simple, direct
            for a in enc.animals():
                a._change_happiness(-3)
        return "A heatwave hit the zoo! Enclosures got dirtier and animals feel stressed."


class DonationDayEvent(Event):
    name = "Donation Day"

    def apply(self, zoo) -> str:
        bonus = random.randint(20, 60)
        zoo._add_money(bonus)
        return f"Community donation day! You received a bonus donation of ${bonus}."


def roll_random_event() -> Event | None:
    # Low chance daily event
    r = random.random()
    if r < 0.08:
        return HeatwaveEvent()
    if r < 0.14:
        return DonationDayEvent()
    return None