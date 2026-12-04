# Reglas de combate por turnos. Sin dibujo ni acceso directo a archivos.
import random

from settings import DAMAGE_RANDOM_MIN, DAMAGE_RANDOM_MAX, FLEE_CHANCE


class CombatService:
    DEFENSE_FACTOR = 0.5

    def __init__(self, skill_repository):
        self.skill_repository = skill_repository

    def calculate_damage(self, attacker, defender, skill_id=None):
        power = 1.0
        if skill_id:
            skill = self.skill_repository.get_skill(skill_id)
            if skill is not None and skill.kind == "damage":
                power = skill.power
        raw = attacker.attack * power - defender.defense * self.DEFENSE_FACTOR
        roll = random.uniform(DAMAGE_RANDOM_MIN, DAMAGE_RANDOM_MAX)
        return max(1, int(raw * roll))

    def attack(self,
