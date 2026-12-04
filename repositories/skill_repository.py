# Repositorio de habilidades: lee data/skills.json.
import json
import os

from models.skill import Skill
from settings import DATA_DIR


class SkillRepository:
    def __init__(self, data_dir=DATA_DIR):
        path = os.path.join(data_dir, "skills.json")
        with open(path, "r", encoding="utf-8") as file:
            entries = json.load(file)
        self._skills = {entry["skill_id"]: Skill.from_dict(entry) for entry in entries}

    def get_skill(self, skill_id):
        return self._skills.get(skill_id)

    def get_all_skills(self):
        return list(self._skills.values())
