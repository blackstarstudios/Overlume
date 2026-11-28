# Entities

class Entity:

    def __init__(self, name: str, health: int, attack: tuple, protection: tuple, level: int) -> None:
        self.name = name
        self.health = health
        self.attack = attack
        self.protection = protection
        self.level = level
        
    def __repr__(self) -> str:
        return f"{self.name} - Level {self.level}"