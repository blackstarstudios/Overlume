# Magic Functions

from abilities.ability import Ability

class Spell:

    def __init__(self, name, description, damage: int, cost: int) -> None:
        self.name = name
        self.description = description
        self.damage = damage
        self.cost = cost

    def __repr__(self) -> str:
        return f"{self.name} - Damage: {self.damage}, Cost: {self.cost} | (SPELL)"

flare_blast = Spell("Flare Blast", "A spark of fire", 10, 10)
fireball = Spell("Fireball", "A ball of fire", 20, 20)
inferno_wall = Spell("Inferno Wall", "A wall of fire", 30, 30)

water_bubble = Spell("Water Bubble", "A stream of bubbles", 10, 10)
aqua_jet = Spell("Aqua Jet", "A blast of hot water", 20, 20)
hydroscythe = Spell("Hydroscythe", "An ultra blade of water", 30, 30)

rock_throw = Spell("Rock Throw", "throw a rock", 10, 10)
stone_spikes = Spell("Stone Spikes", "Hurl a stone spike", 20, 20)
earthquake = Spell("Earthquake", "Cause the area to rupture", 30, 30)

air_gust = Spell("Air Gust", "Release a gust of air", 10, 10)
wind_cutter = Spell("wind Cutter", "A thin slice of air", 20, 20)
tornado = Spell("Tornado", "A raging torrent of wind", 30, 30)

class Magic(Ability):

    def __init__(self, name: str, description: str, spells: list) -> None:
        super().__init__(name, description)
        self.level = 1
        self.spells = spells

    def __repr__(self) -> str:
        return f"{self.name} - Level {self.level} | (MAGIC)"

fire = Magic("Fire Magic", "Magic that uses fire", [flare_blast])
water = Magic("Water Magic", "Magic that uses water", [water_bubble])
earth = Magic("Earth Magic", "Magic that uses earth", [rock_throw])
air = Magic("Air Magic", "Magic that uses air", [air_gust])