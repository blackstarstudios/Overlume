# Player Functions

class User:

    BASE_XP_MULTIPLIER: float = 0.934242432

    def __init__(self, name: str, gender: str, race: str,
                 max_experience: int, max_health: int, max_mana: int, max_aura: int, max_stamina: int,
                 strength: int, defense: int, speed: int, agility: int, profieciency: int, magicka: int, charisma: int, intelligence: int, fortitude: int, luck: int,
                 head: list, chest: list, legs: list, feet: list, ambition: list, skills: list, magic: list, arts: list, powers: list, inventory: list) -> None:
        self.name = name
        self.gender = gender
        self.race = race
        self.titles = ["Voyager"]
        self.jobs = []
        self.experience = 0
        self.max_experience = max_experience
        self.level = 1
        self.reputation = 0
        self.health = max_health
        self.max_health = max_health
        self.mana = max_mana
        self.max_mana = max_mana
        self.aura = max_aura
        self.max_aura = max_aura
        self.stamina = max_stamina
        self.max_stamina = max_stamina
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
        self.attack = tuple
        self.protection = tuple
        self.lums = 0
        self.weapons = tuple
        self.position = tuple
        self.score = 0

    def __repr__(self) -> str:
        return f"{self.name}, the {self.gender} {self.race} {self.jobs[0]}, is level {self.level}"

    def heal(self, amount: int):
        if self.health + amount < self.max_health:
            self.health += amount
        else:
            self.health = self.max_health
        print(f"{self.name}'s health healed to {self.health}")

    def restore(self, amount: int):
        if self.mana + amount < self.max_mana:
            self.mana += amount
        else:
            self.mana = self.max_mana
        print(f"{self.name}'s mana restored to {self.mana}")

    def refresh(self, amount: int):
        if self.aura + amount < self.max_aura:
            self.aura += amount
        else:
            self.aura = self.max_aura
        print(f"{self.name}'s aura refreshed to {self.aura}")

    def recover(self, amount: int):
        if self.stamina + amount < self.max_stamina:
            self.stamina += amount
        else:
            self.stamina = self.max_stamina
        print(f"{self.name}'s stamina recovered to {self.stamina}")

    def levelup(self, amount: int):
        pass

    def character_status(self):
        pass

def character_creation():
    name = "Malgrieve"
    gender = "Male"
    race = "Ivoran"
    max_experience = 100
    max_health = 100
    max_mana = 50
    max_aura = 50
    max_stamina = 100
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

    return User(name, gender, race, max_experience, max_health, max_mana, max_aura, max_stamina,
                strength, defense, speed, agility, profieciency, magicka, charisma, intelligence, fortitude, luck,
                head, chest, legs, feet, ambition, skills, magic, arts, powers, inventory)

player = character_creation()