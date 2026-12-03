"""Contenedor de inyeccion de dependencias.

Aqui se crean y conectan repositorios, servicios y controladores.
"""


class Container:
    """Guarda las dependencias del juego para poder pedirlas desde cualquier parte."""

    def __init__(self):
        self._services = {}

    def register(self, name, instance):
        self._services[name] = instance

    def get(self, name):
        return self._services[name]
