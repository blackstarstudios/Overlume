# Skills

from abilities.ability import Ability

class Feat:

    def __init__(self, name, description, damage: int, cost: int) -> None:
        self.name = name
        self.description = description
        self.damage = damage
        self.cost = cost

    def __repr__(self) -> str:
        return f"{self.name} - Damage: {self.damage}, Cost: {self.cost} | (FEAT)"

crafting1 = Feat("Crafting 1", "Crafting", 10, 10)
crafting2 = Feat("Crafting 2", "Crafting", 20, 20)
crafting3 = Feat("Crafting 3", "Crafting", 30, 30)

slaying1 = Feat("Slaying 1", "Slaying", 10, 10)
slaying2 = Feat("Slaying 2", "Slaying", 20, 20)
slaying3 = Feat("Slaying 3", "Slaying", 30, 30)

spellcasting1 = Feat("Spellcasting 1", "Spellcasting", 10, 10)
spellcasting2 = Feat("Spellcasting 2", "Spellcasting", 20, 20)
spellcasting3 = Feat("Spellcasting 3", "Spellcasting", 30, 30)

cooking1 = Feat("Cooking 1", "Cooking", 10, 10)
cooking2 = Feat("Cooking 2", "Cooking", 20, 20)
cooking3 = Feat("Cooking 3", "Cooking", 30, 30)

class Skill(Ability):

    def __init__(self, name: str, description: str, feats: list) -> None:
        super().__init__(name, description)
        self.level = 1
        self.feats = feats

    def __repr__(self) -> str:
        return f"{self.name} - Level {self.level} | (SKILL)"

crafting = Skill("Crafting", "Skill in crafting items from materials", [crafting1])
slaying = Skill("Slaying", "Skill in eliminating monsters", [slaying1])
spellcasting = Skill("Spellcasting", "Skill in handling spellcasting", [spellcasting1])
cooking = Skill("Cooking", "Skill in preparing food and meals", [cooking1])