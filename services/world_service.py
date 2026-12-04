# Reglas del mundo: colisiones, zonas de encuentro y movimiento del jugador.
import random

from models.enemy import Enemy


class WorldService:
    BLOCKING_TILES = {"#", "~"}
    ENCOUNTER_TILE = "E"

    def __init__(self, map_repository, character_repository):
        self.map_repository = map_repository
        self.character_repository = character_repository

    def get_map(self, map_id):
        return self.map_repository.get_map(map_id)

    def get_spawn(self, map_def):
        return tuple(map_def["spawn"])

    def is_walkable(self, map_def, x, y):
        tiles = map_def["tiles"]
        if y < 0 or y >= len(tiles):
            return False
        row = tiles[y]
        if x < 0 or x >= len(row):
            return False
        return row[x] not in self.BLOCKING_TILES

    def is_encounter_tile(self, map_def, x, y):
        return map_def["tiles"][y][x] == self.ENCOUNTER_TILE

    def try_move(self, game_state, map_def, dx, dy):
        # Devuelve (movido, enemigo_o_None). El enemigo aparece solo en encuentros.
        new_x = game_state.player_x + dx
        new_y = game_state.player_y + dy
        if not self.is_walkable(map_def, new_x, new_y):
            return False, None
        game_state.player_x = new_x
        game_state.player_y = new_y
        if self.is_encounter_tile(map_def, new_x, new_y):
            if random.random() < map_def["encounter_rate"]:
                return True, self.roll_encounter(map_def)
        return True, None

    def roll_encounter(self, map_def):
        enemy_ids = map_def["encounters"]
        if not enemy_ids:
            return None
        enemy_id = random.choice(enemy_ids)
        return self.character_repository.get_enemy(enemy_id)
