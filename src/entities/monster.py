# Monsters

from entities.entity import Entity
import objects.material as material

class Monster(Entity):

    def __init__(self, name: str, health: int, attack: tuple, protection: tuple, level: int, experience: int, drops: list) -> None:
        super().__init__(name, health, attack, protection, level)
        self.experience = experience
        self.drops = drops

    def __repr__(self) -> str:
        return f"{self.name} - Level {self.level}"

slime = Monster("Slime", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
goblin = Monster("Goblin", 25, (5, 0), (0, 0), 1, 5, [material.goblin_ear])
wolf = Monster("Wolf", 25, (5, 0), (0, 0), 1, 5, [material.wolf_hide])
troll = Monster("Troll", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
drake = Monster("Drake", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
salamander = Monster("Salamander", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
skeleton = Monster("name", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
lich = Monster("name", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
bandit = Monster("name", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
angel = Monster("name", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
demon_king = Monster("name", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
sphinx = Monster("name", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
hobgoblin = Monster("name", 25, (5, 0), (0, 0), 1, 5, [material.goblin_ear])
dragon = Monster("Dragon", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
demon = Monster("name", 25, (5, 0), (0, 0), 1, 5, [material.slime_extract])
