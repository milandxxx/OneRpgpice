from dataclasses import dataclass
from turtle import speed
from core.config import MAX_LEVEL


@dataclass
class Character:
    id: str
    name: str
    level: int = 1
    xp: int = 0
    max_hp: int = 100
    hp: int = 100
    attack: int = 10
    defense: int = 5
    speed: int = 8
    max_haki: int = 0
    haki: int = 0


    def is_alive(self):
        return self.hp > 0
    def is_max_level(self):
        return self.level >= MAX_LEVEL
    def take_damage(self, amount):
        applied = min(amount, self.hp)
        self.hp -= applied
        return applied
    def heal(self, amount):
        self.hp = min(self.max_hp, self.hp + max(0, amount))
    def restore_full(self):
        self.hp = self.max_hp
        self.haki = self.max_haki