# Modelo de objeto: pociones, bayas y objetos clave.


class Item:
    def __init__(self, item_id, name, kind, value, description=""):
        self.item_id = item_id
        self.name = name
        self.kind = kind          # "heal", "key" o "berry"
        self.value = value        # cantidad que cura o valor de venta
        self.description = description

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "name": self.name,
            "kind": self.kind,
            "value": self.value,
            "description": self.description,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            item_id=data["item_id"],
            name=data["name"],
            kind=data["kind"],
            value=data["value"],
            description=data.get("description", ""),
        )
