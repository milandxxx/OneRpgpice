# Controlador del menu principal y de carga de partidas.
import pygame

CONFIRM_KEYS = (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE)


class MenuController:
    MAIN_OPTIONS = ["Nueva partida", "Cargar partida", "Salir"]

    def __init__(self, game, save_service, dialog_service):
        self.game = game
        self.save_service = save_service
        self.dialog_service = dialog_service
        self.mode = "main"
        self.options = list(self.MAIN_OPTIONS)
        self.slots = []
        self.cursor = 0
        self.message = ""

    def on_enter(self, **_):
        self._set_main()

    def update(self):
        pass

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key in (pygame.K_UP, pygame.K_w):
            self._move_cursor(-1)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self._move_cursor(1)
        elif event.key == pygame.K_ESCAPE and self.mode == "load":
            self._set_main()
        elif event.key in CONFIRM_KEYS:
            self._confirm()

    def get_view_data(self):
        return {
            "mode": self.mode,
            "options": list(self.options),
            "cursor": self.cursor,
            "message": self.message,
        }

    def _move_cursor(self, delta):
        if self.options:
            self.cursor = (self.cursor + delta) % len(self.options)

    def _set_main(self):
        self.mode = "main"
        self.options = list(self.MAIN_OPTIONS)
        self.slots = []
        self.cursor = 0
        self.message = ""

    def _open_load(self):
        self.slots = self.save_service.list_slots()
        if not self.slots:
            self.message = "No hay partidas guardadas."
            return
        self.mode = "load"
        self.options = ["Partida %d" % slot for slot in self.slots]
        self.cursor = 0
        self.message = ""

    def _confirm(self):
        if self.mode == "main":
            choice = self.options[self.cursor]
            if choice == "Nueva partida":
                self._new_game()
            elif choice == "Cargar partida":
                self._open_load()
            elif choice == "Salir":
                self.game.quit()
        else:
            self._load_slot(self.slots[self.cursor])

    def _new_game(self):
        self.game.state = self.save_service.new_game()
        first_scene = self.dialog_service.get_first_scene()
        self.game.change_scene("dialog", scene_id=first_scene["id"])

    def _load_slot(self, slot):
        state = self.save_service.load(slot)
        if state is None:
            self.message = "La partida no se pudo cargar."
            return
        self.game.state = state
        self.game.change_scene("world")
