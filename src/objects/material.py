# Material Items

from objects.item import Item

class Material(Item):

    def __init__(self, name: str, description: str, value: int) -> None:
        super().__init__(name, description, value)

    def __repr__(self) -> str:
        return super().__repr__()

wood = Material("name", "description", 10)
wolf_hide = Material("name", "description", 10)
iron = Material("name", "description", 10)
goblin_ear = Material("name", "description", 10)
stone = Material("name", "description", 10)
leather = Material("name", "description", 10)
slime_extract = Material("name", "description", 10)
hardwood = Material("name", "description", 10)
obsidian = Material("name", "description", 10)
animal_bone = Material("name", "description", 10)
copper = Material("name", "description", 10)
yordsteel = Material("name", "description", 10)