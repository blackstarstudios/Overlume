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

down_cut = Technique("Down Cut", "A spark of fire", 10, 10)
spinning_slash = Technique("Spinning Slash", "A whirlwind of slashes", 20, 20)
royal_execution = Technique("Royal Execution", "An authorized last attack", 30, 30)

shield_smash = Technique("Shield Smash", "A brunt artack with a shield", 10, 10)
holy_slash = Technique("Holy Slash", "Divinity-infused blade slash", 20, 20)
final_judgement = Technique("Final Judgement", "A peak attack of ultimate judgement", 30, 30)

spell_slash = Technique("Spell Slash", "Mana-infused blade slash", 10, 10)
dual_strikes = Technique("Dual Strikes", "Strike a tatget from a single point twice", 20, 20)
mana_incision = Technique("Mana Incision", "An ultra blade of mana infused aura", 30, 30)

thousand_slashes = Technique("Thousand Slashes", "A move of 1000 cuts targets weak points", 10, 10)
titan_slam = Technique("Titan Slam", "A damaging aerial slam", 20, 20)
kingslayer = Technique("Kingslayer ", "The final beheding move", 30, 30)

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