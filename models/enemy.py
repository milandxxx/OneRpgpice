# Modelo de enemigo. Hereda de Character y agrega recompensas.
from models.character import Character


class Enemy(Character):
    def __init__(self, enemy_id, name, max_hp, attack, defense, speed,
                 exp_reward, berry_reward, skill_ids=None):
        super().__init__(enemy_id, name, max_hp, attack, defense, speed,
                         level=1, exp=0, skill_ids=skill_ids)
        self.exp_reward = exp_reward
        self.berry_reward = berry_reward

    def to_dict(self):
        data = super().to_dict()
        data["exp_reward"] = self.exp_reward
        data["berry_reward"] = self.berry_reward
        return data

    @classmethod
    def from_dict(cls, data):
        enemy = cls(
            enemy_id=data["char_id"],
            name=data["name"],
            max_hp=data["max_hp"],
            attack=data["attack"],
            defense=data["defense"],
            speed=data["speed"],
            exp_reward=data.get("exp_reward", 0),
            berry_reward=data.get("berry_reward", 0),
            skill_ids=data.get("skill_ids", []),
        )
        enemy.hp = data.get("hp", enemy.max_hp)
        return enemy
