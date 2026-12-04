# Reglas de inventario: anadir y usar objetos, y manejar berries.


class InventoryService:
    def __init__(self, item_repository):
        self.item_repository = item_repository

    def add_item(self, game_state, item_id, amount=1):
        if self.item_repository.get_item(item_id) is None:
            return False
        game_state.inventory.add(item_id, amount)
        return True

    def get_usable_items(self, game_state):
        # Devuelve pares (objeto, cantidad) de objetos curativos con existencias
        usable = []
        for item_id, count in game_state.inventory.items.items():
            item = self.item_repository.get_item(item_id)
            if item is not None and item.kind == "heal" and count > 0:
                usable.append((item, count))
        return usable

    def use_item(self, game_state, item_id, target):
        # Devuelve la cantidad curada, o None si no se pudo usar
        item = self.item_repository.get_item(item_id)
        if item is None or item.kind != "heal":
            return None
        if game_state.inventory.get_count(item_id) == 0:
            return None
        healed = target.heal(item.value)
        game_state.inventory.remove(item_id, 1)
        return healed

    def add_berries(self, game_state, amount):
        game_state.inventory.add_berries(max(0, int(amount)))

    def get_berries(self, game_state):
        return game_state.inventory.berries
