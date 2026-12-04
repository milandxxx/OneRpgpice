# Repositorio de partidas: guarda y carga JSON en saves/. Sin reglas de juego.
import json
import os

from settings import SAVES_DIR


class SaveRepository:
    SAVE_SLOTS = 3

    def __init__(self, saves_dir=SAVES_DIR):
        self.saves_dir = saves_dir
        os.makedirs(self.saves_dir, exist_ok=True)

    def _path(self, slot):
        return os.path.join(self.saves_dir, "slot_%d.json" % int(slot))

    def save_game(self, slot, data):
        with open(self._path(slot), "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def load_game(self, slot):
        path = self._path(slot)
        if not os.path.exists(path):
            return None
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    def has_save(self, slot):
        return os.path.exists(self._path(slot))

    def list_slots(self):
        return [slot for slot in range(1, self.SAVE_SLOTS + 1) if self.has_save(slot)]
