# Repositorio de historia: lee data/story.json.
# Devuelve diccionarios tal cual; DialogService es quien los interpreta.
import json
import os

from settings import DATA_DIR


class StoryRepository:
    def __init__(self, data_dir=DATA_DIR):
        path = os.path.join(data_dir, "story.json")
        with open(path, "r", encoding="utf-8") as file:
            self._data = json.load(file)

    def get_chapter(self):
        return self._data["chapter"]

    def get_first_scene_id(self):
        return self._data["scenes"][0]["id"]

    def get_scene(self, scene_id):
        for scene in self._data["scenes"]:
            if scene["id"] == scene_id:
                return scene
        return None
