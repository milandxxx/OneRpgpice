from dataclasses import dataclass

from core.config import DODGE_COOLDOWN


@dataclass
class CombatState:
    attack_cooldown: float = 0.0
    dodge_cooldow: float = 0.0
    dodge_timer: float = 0.0    
    def update(self, dt: float):
        self.attack_cooldown = max(0.0, self.attack_cooldown - dt)
        self.dodge_cooldow = max(0.0, self.dodge_cooldow - dt)
        self.dodge_timer = max(0.0, self.dodge_timer - dt)


    def can_attack(self):
        return self.attack_cooldown <= 0.0


    def can_dodge(self):
        return self.dodge_cooldow <= 0.0


    def is_invulnerable(self):
        return self.dodge_timer > 0.0
    

    def start_attack(self, cooldown):
        self.attack_cooldown = cooldown


    def start_dodge(self, duration, cooldown):
        self.dodge_timer = duration
        self.dodge_cooldow = cooldown