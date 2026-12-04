# Representacion del mapa como datos, sin dibujo.
# La vista de mundo lo usa para dibujar; las reglas de movimiento siguen en WorldService.


class Tilemap:
    BLOCKING_TILES = {"#", "~"}
    ENCOUNTER_TILE = "E"

    def __init__(self, map_def):
        self.map_id = map_def["id"]
        self.name = map_def["name"]
        self.tiles = list(map_def["tiles"])
        self.spawn = tuple(map_def["spawn"])
        self.encounter_rate = map_def["encounter_rate"]
        self.encounters = list(map_def["encounters"])

        self.height = len(self.tiles)
        self.width = len(self.tiles[0]) if self.tiles else 0
        for row in self.tiles:
            if len(row) != self.width:
                raise ValueError("El mapa %s tiene filas de distinto ancho" % self.map_id)

    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def tile_at(self, x, y):
        if not self.in_bounds(x, y):
            return None
        return self.tiles[y][x]

    def is_walkable(self, x, y):
        tile = self.tile_at(x, y)
        return tile is not None and tile not in self.BLOCKING_TILES

    def is_encounter_tile(self, x, y):
        return self.tile_at(x, y) == self.ENCOUNTER_TILE
