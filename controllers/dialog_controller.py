# Controlador de dialogos: avanza lineas y decide que sigue (batalla, otra escena o mundo).
import pygame

CONFIRM_KEYS = (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE)


class DialogController:
    def __init__(self, game, dialog_service):
        self.game = game
        self.dialog_service = dialog_service
        self.scene = None
        self.lines = []
        self.index = 0

    def on_enter(self, scene_id, **_):
        self.scene = self.dialog_service.get_scene(scene_id)
        self.lines = self.dialog_service.get_lines(self.scene)
        self.index = 0

    def update(self):
        pass

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN or event.key not in CONFIRM_KEYS:
            return
        self.index += 1
        if self.index >= len(self.lines):
            self._finish()

    def get_view_data(self):
        line = self.lines[self.index] if self.index < len(self.lines) else None
        return {
            "speaker": line["speaker"] if line else "",
            "text": line["text"] if line else "",
            "index": self.index,
            "total": len(self.lines),
        }

    def _finish(self):
        scene = self.scene
        state = self.game.state
        self.dialog_service.mark_scene_done(state, scene["id"])
        self.dialog_service.apply_recruit(state, scene)

        next_id = self.dialog_service.get_next_scene_id(scene)
        battle_id = self.dialog_service.get_battle_enemy_id(scene)
        if battle_id:
            enemy = self.dialog_service.create_scene_enemy(scene)
            self.game.change_scene("battle", enemy=enemy, after_scene=next_id)
            return
        if next_id and self._can_chain(next_id):
            self.game.change_scene("dialog", scene_id=next_id)
            return
        self.game.change_scene("world")

    def _can_chain(self, scene_id):
        # Una escena con disparador espera a que el jugador llegue a su mapa
        next_scene = self.dialog_service.get_scene(scene_id)
        return next_scene is not None and not next_scene.get("trigger")
