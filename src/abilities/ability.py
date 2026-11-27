# Basic Abilities Functions

class Ability:

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description

    def __repr__(self) -> str:
        return f"{self.name} - {self.description}"