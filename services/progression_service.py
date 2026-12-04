# Reglas de experiencia y subida de nivel. Sin acceso a datos.


class ProgressionService:
    EXP_BASE = 50
    LEVEL_HP = 15
    LEVEL_ATTACK = 3
    LEVEL_DEFENSE = 2
    LEVEL_SPEED = 1

    def exp_for_next_level(self, level):
        return self.EXP_BASE * level

    def gain_exp(self, character, amount):
        # Devuelve cuantos niveles subio el personaje
        character.exp += max(0, int(amount))
        levels_gained = 0
        while character.exp >= self.exp_for_next_level(character.level):
            character.exp -= self.exp_for_next_level(character.level)
            self._level_up(character)
            levels_gained += 1
        return levels_gained

    def distribute_exp(self, party, amount):
        # Reparte la experiencia entre los miembros vivos del equipo
        alive = [member for member in party if member.is_alive()]
        if not alive:
            return {}
        share = max(0, int(amount)) // len(alive)
        result = {}
        for member in alive:
            result[member.char_id] = self.gain_exp(member, share)
        return result

    def _level_up(self, character):
        character.level += 1
        character.max_hp += self.LEVEL_HP
        character.hp += self.LEVEL_HP
        character.attack += self.LEVEL_ATTACK
        character.defense += self.LEVEL_DEFENSE
        character.speed += self.LEVEL_SPEED
