# Repositorio de objetos: lee data/items.json.
import json
import os

from models.item import Item
from settings import DATA_DIR


class ItemRepository:
    def __init__(self, data_dir=DATA_DIR):
        path = os.path.join(data_dir, "items.json")
        with open(path, "r", encoding="utf-8") as file:
            entries = json.load(file)
        self._items = {entry["item_id"]: Item.from_dict(entry) for entry in entries}

    def get_item(self, item_id):
        return self._items.get(item_id)

    def get_all_items(self):
        return list(self._items.values())
