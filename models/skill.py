# Modelo de habilidad. Sin logica de dano; eso vive en CombatService.


class Skill:
    def __init__(self, skill_id, name, cost, power, kind):
        self.skill_id = skill_id
        self.name = name
        self.cost = cost      # costo de energia o puntos
        self.power = power    # poder base de la habilidad
        self.kind = kind      # "damage" o "heal"

    def to_dict(self):
        return {
            "skill_id": self.skill_id,
            "name": self.name,
            "cost": self.cost,
            "power": self.power,
            "kind": self.kind,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            skill_id=data["skill_id"],
            name=data["name"],
            cost=data["cost"],
            power=data["power"],
            kind=data["kind"],
        )
