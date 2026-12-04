# Modelo de inventario: cantidades de objetos y berries.
# No aplica reglas de juego; eso lo hace InventoryService.


class Inventory:
    def __init__(self, items=None, berries=0):
        self.items = dict(items) if items else {}   # item_id -> cantidad
        self.berries = berries

    def get_count(self, item_id):
        return self.items.get(item_id, 0)

    def add(self, item_id, amount=1):
        self.items[item_id] = self.get_count(item_id) + amount

    def remove(self, item_id, amount=1):
        current = self.get_count(item_id)
        if current < amount:
            return False
        if current - amount == 0:
            del self.items[item_id]
        else:
            self.items[item_id] = current - amount
        return True

    def add_berries(self, amount):
        self.berries += amount

    def spend_berries(self, amount):
        if self.berries < amount:
            return False
        self.berries -= amount
        return True

    def to_dict(self):
        return {"items": dict(self.items), "berries": self.berries}

    @classmethod
    def from_dict(cls, data):
        return cls(items=data.get("items", {}), berries=data.get("berries", 0))
