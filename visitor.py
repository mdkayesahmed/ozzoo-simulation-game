class Visitor:
    """Represents a visitor. Satisfaction influences donation chance."""

    def __init__(self, satisfaction: int):
        self.satisfaction = max(0, min(100, satisfaction))

    def donation_amount(self) -> int:
        # Simple donation rule: happier visitors donate more often
        if self.satisfaction >= 85:
            return 5
        if self.satisfaction >= 70:
            return 2
        return 0