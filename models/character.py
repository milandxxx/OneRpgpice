class Character:
    def __init__(self, char_id, name, max_hp, attack, defense, speed,
                 level=1, exp=0, skill_ids=None):
        self.char_id = char_id
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.attack = attack
        self.defense = defense
        self.speed = speed
        self.level = level
        self.exp = exp
        self.skill_ids = list(skill_ids) if skill_ids else []

    def is_alive(self):
        return self.hp > 0

  
    def take_damage(self, amount):
        # Devuelve el dano realmente aplicado
        applied = max(0, int(amount))
        self.hp = max(0, self.hp - applied)
        return applied

  
    def heal(self, amount):
        # Devuelve la curacion realmente aplicada
        before = self.hp
        self.hp = min(self.max_hp, self.hp + max(0, int(amount)))
        return self.hp - before

  
    def full_restore(self):
        self.hp = self.max_hp

  
    def to_dict(self):
        return {
            "char_id": self.char_id,
            "name": self.name,
            "max_hp": self.max_hp,
            "hp": self.hp,
            "attack": self.attack,
            "defense": self.defense,
            "speed": self.speed,
            "level": self.level,
            "exp": self.exp,
            "skill_ids": list(self.skill_ids),
        }

  
    @classmethod
    def from_dict(cls, data):
        character = cls(
            char_id=data["char_id"],
            name=data["name"],
            max_hp=data["max_hp"],
            attack=data["attack"],
            defense=data["defense"],
            speed=data["speed"],
            level=data.get("level", 1),
            exp=data.get("exp", 0),
            skill_ids=data.get("skill_ids", []),
        )
        character.hp = data.get("hp", character.max_hp)
        return character
