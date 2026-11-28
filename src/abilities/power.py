# Powers

from abilities.ability import Ability

class Gift:

    def __init__(self, name, description, damage: int, cost: int) -> None:
        self.name = name
        self.description = description
        self.damage = damage
        self.cost = cost

    def __repr__(self) -> str:
        return f"{self.name} - Damage: {self.damage}, Cost: {self.cost} | (GIFT)"

regeneration1 = Gift("regeneration 1", "regeneration", 10, 10)
regeneration2 = Gift("regeneration 2", "regeneration", 20, 20)
regeneration3 = Gift("regeneration 3", "regeneration", 30, 30)

overpower1 = Gift("overpower 1", "overpower", 10, 10)
overpower2 = Gift("overpower 2", "overpower", 20, 20)
overpower3 = Gift("overpower 3", "overpower", 30, 30)

argonaut1 = Gift("argonaut 1", "argonaut", 10, 10)
argonaut2 = Gift("argonaut 2", "argonaut", 20, 20)
argonaut3 = Gift("argonaut 3", "argonaut", 30, 30)

dracomail_armor1 = Gift("dracomail_armor 1", "dracomail_armor", 10, 10)
dracomail_armor2 = Gift("dracomail_armor 2", "dracomail_armor", 20, 20)
dracomail_armor3 = Gift("dracomail_armor 3", "dracomail_armor", 30, 30)

class Power(Ability):

    def __init__(self, name: str, description: str, gifts: list) -> None:
        super().__init__(name, description)
        self.level = 1
        self.gifts = gifts

    def __repr__(self) -> str:
        return f"{self.name} - Level {self.level} | (POWER)"

regeneration = Power("Regeneration", "Fast regeneration", [regeneration1])
overpower = Power("Overpower", "The ability to maximize your muscles and boost strength", [overpower1])
argonaut = Power("Argonaut", "Ability to overcome adversity and shine the hero's light", [argonaut1])
dracomail_armor = Power("Dracomail Armor", "Ability to cover the flesh in draconic armor", [dracomail_armor1])