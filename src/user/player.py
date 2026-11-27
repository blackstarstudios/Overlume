# Player Functions

class User:

    BASE_XP_MULTIPLIER: float = 0.934242432

    def __init__(self, name: str, gender: str, race: str,
                 xpmax: int, hpmax: int, mpmax: int, apmax: int, spmax: int,
                 strength: int, defense: int, speed: int, agility: int, profieciency: int, magicka: int, charisma: int, intelligence: int, fortitude: int, luck: int,
                 head: list, chest: list, legs: list, feet: list, ambition: list, skills: list, magic: list, arts: list, powers: list, inventory: list) -> None:
        self.name = name
        self.gender = gender
        self.race = race
        self.titles = ["Voyager"]
        self.jobs = []
        self.xp = 0
        self.xpmax = xpmax
        self.lvl = 1
        self.rep = 0
        self.hp = hpmax
        self.hpmax = hpmax
        self.mp = mpmax
        self.mpmax = mpmax
        self.ap = apmax
        self.apmax = apmax
        self.sp = spmax
        self.spmax = spmax
        self.strength = strength
        self.defense = defense
        self.speed = speed
        self.agility = agility
        self.profieciency = profieciency
        self.magicka = magicka
        self.charisma = charisma
        self.intelligence = intelligence
        self.fortitude = fortitude
        self.luck = luck
        self.head = head
        self.chest = chest
        self.legs = legs
        self.feet = feet
        self.ambition = ambition
        self.skills = skills
        self.magic = magic
        self.arts = arts
        self.powers = powers
        self.companions = []
        self.party = []
        self.inventory = inventory
        self.prot = int
        self.magic_prot = int
        self.atk = int
        self.magic_atk = int
        self.lums = 0
        self.primary = []
        self.secondary = []
        self.x = 0
        self.y = 0
        self.score = 0

    def __repr__(self) -> str:
        return f"{self.name}, the {self.gender} {self.race} {self.jobs[0]}, is LVL {self.lvl}"
    
    def heal(self, amount: int):
        if self.hp + amount < self.hpmax:
            self.hp += amount
        else:
            self.hp = self.hpmax
        print(f"{self.name}'s health healed to {self.hp}")

    def restore(self, amount: int):
        if self.mp + amount < self.mpmax:
            self.mp += amount
        else:
            self.mp = self.mpmax
        print(f"{self.name}'s mana restored to {self.mp}")

    def refresh(self, amount: int):
        if self.ap + amount < self.apmax:
            self.ap += amount
        else:
            self.ap = self.apmax
        print(f"{self.name}'s aura refreshed to {self.ap}")

    def recover(self, amount: int):
        if self.sp + amount < self.spmax:
            self.sp += amount
        else:
            self.sp = self.spmax
        print(f"{self.name}'s stamina recovered to {self.sp}")

    def levelup(self, amount: int):
        pass

    def character_status(self):
        pass

def character_creation():
    name = "Malgrieve"
    gender = "Male"
    race = "Ivoran"
    xpmax = 100
    hpmax = 100
    mpmax = 50
    apmax = 50
    spmax = 100
    strength = 10
    defense = 10
    speed = 10
    agility = 10
    profieciency = 10
    magicka = 10
    charisma = 10
    intelligence = 10
    fortitude = 10
    luck = 10
    head = []
    chest = []
    legs = []
    feet = []
    ambition = []
    skills = []
    magic = []
    arts = []
    powers = []
    inventory = []

    return User(name, gender, race, xpmax, hpmax, mpmax, apmax, spmax,
                strength, defense, speed, agility, profieciency, magicka, charisma, intelligence, fortitude, luck,
                head, chest, legs, feet, ambition, skills, magic, arts, powers, inventory)

player = character_creation()