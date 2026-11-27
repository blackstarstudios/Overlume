# Powers

# Battle Arts

from abilities.ability import Ability

class Technique:

    def __init__(self, name, description, damage: int, cost: int) -> None:
        self.name = name
        self.description = description
        self.damage = damage
        self.cost = cost

    def __repr__(self) -> str:
        return f"{self.name} - Damage: {self.damage}, Cost: {self.cost} | (TECHNIQUE)"

down_cut = Technique("Flare Blast", "A spark of fire", 10, 10)
spinning_slash = Technique("Fireball", "A ball of fire", 20, 20)
royal_execution = Technique("Inferno Wall", "A wall of fire", 30, 30)

shield_smash = Technique("Water Bubble", "A stream of bubbles", 10, 10)
holy_slash = Technique("Aqua Jet", "A blast of hot water", 20, 20)
final_judgement = Technique("Hydroscythe", "An ultra blade of water", 30, 30)

rock_throw = Technique("Rock Throw", "throw a rock", 10, 10)
stone_spikes = Technique("Stone Spikes", "Hurl a stone spike", 20, 20)
earthquake = Technique("Earthquake", "Cause the area to rupture", 30, 30)

air_gust = Technique("Air Gust", "Release a gust of air", 10, 10)
wind_cutter = Technique("wind Cutter", "A thin slice of air", 20, 20)
tornado = Technique("Tornado", "A raging torrent of wind", 30, 30)

class BattleArt(Ability):

    def __init__(self, name: str, description: str, techniques: list) -> None:
        super().__init__(name, description)
        self.level = 1
        self.techniques = techniques

    def __repr__(self) -> str:
        return f"{self.name} - Level {self.level} | (ART)"

kingsguard = BattleArt("Kingsguard Art", "Art that guard's the king", [down_cut])
palantir = BattleArt("Palantir Art", "Art that maintains the Lord's Justice", [shield_smash])
arcane_battler = BattleArt("Arcane Battler Art", "Art that infuses weaponplay and magic", [rock_throw])
dragon_slayer = BattleArt("Dragon Slayer Art", "Art that maximizes killing intent for dragons", [air_gust])

# overpower
# argonaut
# dracomail armor