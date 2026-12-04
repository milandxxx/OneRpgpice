# Reglas de dialogos y escenas de historia. Interpreta los datos de story.json.


class DialogService:
    def __init__(self, story_repository, character_repository):
        self.story_repository = story_repository
        self.character_repository = character_repository

    def get_scene(self, scene_id):
        return self.story_repository.get_scene(scene_id)

    def get_first_scene(self):
        return self.get_scene(self.story_repository.get_first_scene_id())

    def get_lines(self, scene):
        return scene["lines"]

    def get_next_scene_id(self, scene):
        return scene.get("next")

    def get_battle_enemy_id(self, scene):
        return scene.get("battle")

    def mark_scene_done(self, game_state, scene_id):
        game_state.set_flag("scene_" + scene_id)

    def apply_recruit(self, game_state, scene):
        # Anade al personaje de la escena si aun no esta en el equipo
        char_id = scene.get("recruit")
        if not char_id or game_state.has_flag("recruited_" + char_id):
            return None
        character = self.character_repository.get_character(char_id)
        if character is None:
            return None
        game_state.party.append(character)
        game_state.set_flag("recruited_" + char_id)
        return character
