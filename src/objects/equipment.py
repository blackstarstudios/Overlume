# Equipment Items

from objects.item import Item

class Equipment(Item):

    def __init__(self, name: str, description: str, effect: int, value: int) -> None:
        super().__init__(name, description, value)
        self.effect = effect

    def __repr__(self) -> str:
        return super().__repr__()

lantern = Equipment("name", "description", 10, 10)
sleeping_bag = Equipment("name", "description", 10, 10)
rope = Equipment("name", "description", 10, 10)
axe = Equipment("name", "description", 10, 10)
pickaxe = Equipment("name", "description", 10, 10)
utility_knife = Equipment("name", "description", 10, 10)