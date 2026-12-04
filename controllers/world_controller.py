# Controlador del mundo: movimiento, puertas, encuentros, disparadores y guardado rapido.
import pygame

MOVE_KEYS = {
    pygame.K_UP: (0, -1),
    pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0),
    pygame.K_d: (1, 0),
}
QUICK_SAVE_SLOT = 1


class WorldController:
    def __init__(self, game, world_service, save_service, dialog_service):
        self.game = game
        self.world_service = world_service
        self.save_service = save_service
        self.dialog_service = dialog_service
        self.map_def = None
        self.message = ""
        self.check_triggers = False

    def on_enter(self, **_):
        self.map_def = self.world_service.get_map(self.game.state.current_map)
        self.check_triggers = True

    def update(self):
        if not self.check_triggers:
            return
        self.check_triggers = False
        scene = self.dialog_service.get_pending_scene(
            self.game.state, self.game.state.current_map
        )
        if scene is not None:
            self.game.change_scene("dialog", scene_id=scene["id"])

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key in MOVE_KEYS:
            self._move(*MOVE_KEYS[event.key])
        elif event.key == pygame.K_F5:
            self._quick_save()
        elif event.key == pygame.K_F9:
            self._quick_load()
        elif event.key == pygame.K_ESCAPE:
            self.game.change_scene("menu")

    def get_view_data(self):
        return {
            "map": self.map_def,
            "state": self.game.state,
            "message": self.message,
        }

    def _move(self, dx, dy):
        state = self.game.state
        moved, enemy = self.world_service.try_move(state, self.map_def, dx, dy)
        if not moved:
            return
        exit_def = self.world_service.find_exit(self.map_def, state.player_x, state.player_y)
        if exit_def is not None:
            state.current_map = exit_def["to"]
            state.player_x, state.player_y = exit_def["spawn"]
            self.on_enter()
            return
        if enemy is not None:
            self.game.change_scene("battle", enemy=enemy, after_scene=None)

    def _quick_save(self):
        self.save_service.save(self.game.state, QUICK_SAVE_SLOT)
        self.message = "Partida guardada en la ranura %d." % QUICK_SAVE_SLOT

    def _quick_load(self):
        state = self.save_service.load(QUICK_SAVE_SLOT)
        if state is None:
            self.message = "No hay partida en la ranura %d." % QUICK_SAVE_SLOT
            return
        self.game.state = state
        self.on_enter()
        self.message = "Partida cargada."
