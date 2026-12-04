# Repositorio de mapas: entrega copias de las definiciones de world/maps.py.
# Se copian para que ninguna capa modifique la definicion original.
import copy

from world.maps import MAP_DEFINITIONS


class MapRepository:
    def get_map(self, map_id):
        definition = MAP_DEFINITIONS.get(map_id)
        if definition is None:
            return None
        return copy.deepcopy(definition)

    def get_all_map_ids(self):
        return list(MAP_DEFINITIONS.keys())
