# Contenedor de inyeccion de dependencias: crea repositorios y servicios
# y los conecta. Los controladores se agregan en el bloque de controladores.
from repositories.character_repository import CharacterRepository
from repositories.skill_repository import SkillRepository
from repositories.item_repository import ItemRepository
from repositories.map_repository import MapRepository
from repositories.story_repository import StoryRepository
from repositories.save_repository import SaveRepository

from services.combat_service import CombatService
from services.progression_service import ProgressionService
from services.inventory_service import InventoryService
from services.world_service import WorldService
from services.dialog_service import DialogService
from services.save_service import SaveService


class Container:
    def __init__(self):
        # Repositorios
        self.character_repository = CharacterRepository()
        self.skill_repository = SkillRepository()
        self.item_repository = ItemRepository()
        self.map_repository = MapRepository()
        self.story_repository = StoryRepository()
        self.save_repository = SaveRepository()

        # Servicios: reciben repositorios por constructor
        self.combat_service = CombatService(self.skill_repository)
        self.progression_service = ProgressionService()
        self.inventory_service = InventoryService(self.item_repository)
        self.world_service = WorldService(self.map_repository, self.character_repository)
        self.dialog_service = DialogService(self.story_repository, self.character_repository)
        self.save_service = SaveService(
            self.save_repository, self.character_repository, self.map_repository
        )
