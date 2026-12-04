# Repositorio de personajes: lee data/characters.json. Sin reglas de juego.
# Cada llamada devuelve un objeto nuevo, para que el estado de combate
# no se comparta entre batallas.
import json
import os

from models.character import Character
from models.enemy import Enemy
from settings import DATA_DIR


class CharacterRepository:
    def __init__(self, data_dir=DATA_DIR):
        path = os.path.join(data_dir, "characters.json")
        with open(path, "r", encoding="utf-8") as file:
            self._data = json.load(file)

    def get_character(self, char_id):
        for entry in self._data["players"]:
            if entry["char_id"] == char_id:
                return Character.from_dict(entry)
        return None

    def get_all_characters(self):
        return [Character.from_dict(entry) for entry in self._data["players"]]

    def get_enemy(self, enemy_id):
        for entry in self._data["enemies"]:
            if entry["char_id"] == enemy_id:
                return Enemy.from_dict(entry)
        return None
