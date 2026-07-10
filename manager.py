class Manager:
    """Represents the player/manager (mainly for clean design + UML)."""

    def __init__(self, name: str):
        self.name = name

    def __str__(self) -> str:
        return f"Manager: {self.name}"