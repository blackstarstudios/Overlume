# NPCs

from entities.entity import Entity

class NPC(Entity):

    def __init__(self, name: str, health: int, attack: tuple, protection: tuple, level: int) -> None:
        super().__init__(name, health, attack, protection, level)

    def __repr__(self) -> str:
        return f"{self.name} - Level {self.level}"

guild_attendant = NPC("name", 25, (5, 0), (0, 0), 1)
blacksmith = NPC("name", 25, (5, 0), (0, 0), 1)
trader = NPC("name", 25, (5, 0), (0, 0), 1)
mayor = NPC("name", 25, (5, 0), (0, 0), 1)
mercenary_hire = NPC("name", 25, (5, 0), (0, 0), 1)
student_mage_hire = NPC("name", 25, (5, 0), (0, 0), 1)
elf_ranger_hire = NPC("name", 25, (5, 0), (0, 0), 1)