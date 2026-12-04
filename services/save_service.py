# Orquesta nueva partida, guardado y carga. Usa repositorios y GameState.
from models.game_state import GameState
from models.inventory import Inventory


class SaveService:
    START_CHARACTER_ID = "luffy"
    START_MAP_ID = "foosha"

    def __init__(self, save_repository, character_repository, map_repository):
        self.save_repository = save_repository
        self.character_repository = character_repository
        self.map_repository = map_repository

    def new_game(self):
        luffy = self.character_repository.get_character(self.START_CHARACTER_ID)
        map_def = self.map_repository.get_map(self.START_MAP_ID)
        spawn_x, spawn_y = map_def["spawn"]
        return GameState(
            party=[luffy],
            inventory=Inventory(),
            current_map=self.START_MAP_ID,
            player_x=spawn_x,
            player_y=spawn_y,
        )

    def save(self, game_state, slot):
        self.save_repository.save_game(slot, game_state.to_dict())
        return True

    def load(self, slot):
        data = self.save_repository.load_game(slot)
        if data is None:
            return None
        return GameState.from_dict(data)

    def list_slots(self):
        return self.save_repository.list_slots()
