# Wearable Items

from objects.item import Item

class Wearable(Item):

    def __init__(self, name: str, description: str, protction: tuple, value: int) -> None:
        super().__init__(name, description, value)
        self.protection = protction

    def __repr__(self) -> str:
        return super().__repr__()

backpack = Wearable("name", "description", (5, 0), 10)
chestplate = Wearable("name", "description", (10, 0), 10)
helmet = Wearable("name", "description", (10, 0), 10)
boots = Wearable("name", "description", (10, 0), 10)
leggings = Wearable("name", "description", (10, 0), 10)