# Collectible Items

from objects.item import Item

class Collectible(Item):

    def __init__(self, name: str, description: str, value: int) -> None:
        super().__init__(name, description, value)

    def __repr__(self) -> str:
        return super().__repr__()

sewer_key = Collectible("name", "description", 10)
ancient_tome = Collectible("name", "description", 10)
old_kings_sword = Collectible("name", "description", 10)