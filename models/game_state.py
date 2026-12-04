# Estado completo de la partida. Solo datos, sin pygame.
from models.inventory import Inventory


class GameState:
    def __init__(self, party=None, inventory=None, current_map="foosha",
                 player_x=0, player_y=0, story_flags=None, story_step=0):
        self.party = list(party) if party else []          # lista de Character
        self.inventory = inventory if inventory else Inventory()
        self.current_map = current_map
        self.player_x = player_x
        self.player_y = player_y
        self.story_flags = set(story_flags) if story_flags else set()
        self.story_step = story_step

    def has_flag(self, flag):
        return flag in self.story_flags

    def set_flag(self, flag):
        self.story_flags.add(flag)

    def to_dict(self):
        return {
            "party": [member.to_dict() for member in self.party],
            "inventory": self.inventory.to_dict(),
            "current_map": self.current_map,
            "player_x": self.player_x,
            "player_y": self.player_y,
            "story_flags": sorted(self.story_flags),
            "story_step": self.story_step,
        }
