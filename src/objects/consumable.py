# Consumable Items

from objects.item import Item

class Consumable(Item):

    def __init__(self, name: str, description: str, effect: int, value: int) -> None:
        super().__init__(name, description, value)
        self.effect = effect

    def __repr__(self) -> str:
        return super().__repr__()

bread = Consumable("name", "description", 10, 10)
abble = Consumable("name", "description", 10, 10)
home_cooked_meal = Consumable("name", "description", 10, 10)
abble_pie = Consumable("name", "description", 10, 10)
health_potion = Consumable("name", "description", 10, 10)
mana_potion = Consumable("name", "description", 10, 10)
energy_potion = Consumable("name", "description", 10, 10)