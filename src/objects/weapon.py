# Weapon Items

from objects.item import Item

class Weapon(Item):

    def __init__(self, name: str, description: str, attack: tuple, protection: tuple, durability: int, value: int) -> None:
        super().__init__(name, description, value)
        self.attack = attack
        self.protection = protection
        self.durability = durability

    def __repr__(self) -> str:
        return super().__repr__()

dagger = Weapon("Dagger", "description", (10, 0), (0, 0), 100, 100)
longsword = Weapon("Longsword", "description", (20, 0), (0, 0), 100, 100)
battleaxe = Weapon("Battleaxe", "description", (30, 0), (0, 0), 100, 100)
spear = Weapon("Spear", "description", (10, 0), (0, 0), 100, 100)
shield = Weapon("Shield", "description", (10, 0), (50, 0), 100, 100)
magistaff = Weapon("Magistaff", "description", (5, 20), (0, 0), 100, 100)
warhammer = Weapon("Warhammer", "description", (50, 0), (0, 0), 100, 100)
scythe = Weapon("Scythe", "description", (40, 0), (0, 0), 100, 100)