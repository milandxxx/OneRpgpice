# Controlador de combate por turnos. Coordina servicios; no dibuja.
import pygame

CONFIRM_KEYS = (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE)
MAX_LOG = 6


class BattleController:
    ACTIONS = ["Atacar", "Habilidad", "Objeto", "Huir"]

    def __init__(self, game, combat_service, progression_service, inventory_service):
        self.game = game
        self.combat_service = combat_service
        self.progression_service = progression_service
        self.inventory_service = inventory_service
        self.enemy = None
        self.after_scene = None
        self.phase = "menu"
        self.options = list(self.ACTIONS)
        self.cursor = 0
        self.skill_options = []
        self.item_options = []
        self.actor_index = 0
        self.log = []

    def on_enter(self, enemy, after_scene=None, **_):
        self.enemy = enemy
        self.after_scene = after_scene
        self.actor_index = 0
        self.log = []
        self._add_log("Aparece %s!" % enemy.name)
        self._set_menu()

    def update(self):
        pass

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if self.phase in ("victory", "defeat", "fled"):
            if event.key in CONFIRM_KEYS:
                self._leave()
            return
        if event.key in (pygame.K_UP, pygame.K_w):
            self._move_cursor(-1)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self._move_cursor(1)
        elif event.key == pygame.K_ESCAPE and self.phase in ("skill", "item"):
            self._set_menu()
        elif event.key in CONFIRM_KEYS:
            self._confirm()

    def get_actor(self):
        alive = self._alive_members()
        if not alive:
            return None
        return alive[self.actor_index % len(alive)]

    def get_view_data(self):
        return {
            "enemy": self.enemy,
            "party": list(self.game.state.party),
            "actor": self.get_actor(),
            "phase": self.phase,
            "options": list(self.options),
            "cursor": self.cursor,
            "log": list(self.log),
        }

    def _alive_members(self):
        return [member for member in self.game.state.party if member.is_alive()]

    def _add_log(self, text):
        self.log.append(text)
        self.log = self.log[-MAX_LOG:]

    def _move_cursor(self, delta):
        if self.options:
            self.cursor = (self.cursor + delta) % len(self.options)

    def _set_menu(self):
        self.phase = "menu"
        self.options = list(self.ACTIONS)
        self.cursor = 0

    def _confirm(self):
        if self.phase == "menu":
            choice = self.options[self.cursor]
            if choice == "Atacar":
                self._attack(None)
            elif choice == "Habilidad":
                self._open_skills()
            elif choice == "Objeto":
                self._open_items()
            elif choice == "Huir":
                self._try_flee()
        elif self.phase == "skill":
            self._attack(self.skill_options[self.cursor].skill_id)
        elif self.phase == "item":
            self._use_item(self.item_options[self.cursor][0].item_id)

    def _open_skills(self):
        actor = self.get_actor()
        skills = self.combat_service.get_damage_skills(actor)
        if not skills:
            self._add_log("%s no tiene habilidades." % actor.name)
            return
        self.skill_options = skills
        self.phase = "skill"
        self.options = [skill.name for skill in skills]
        self.cursor = 0

    def _open_items(self):
        usable = self.inventory_service.get_usable_items(self.game.state)
        if not usable:
            self._add_log("No tienes objetos curativos.")
            return
        self.item_options = usable
        self.phase = "item"
        self.options = ["%s x%d" % (item.name, count) for item, count in usable]
        self.cursor = 0

    def _attack(self, skill_id):
        actor = self.get_actor()
        damage = self.combat_service.attack(actor, self.enemy, skill_id)
        self._add_log("%s hace %d de dano a %s." % (actor.name, damage, self.enemy.name))
        self._end_player_turn()

    def _use_item(self, item_id):
        actor = self.get_actor()
        healed = self.inventory_service.use_item(self.game.state, item_id, actor)
        if healed is None:
            self._add_log("No se pudo usar el objeto.")
            self._set_menu()
            return
        self._add_log("%s recupera %d HP." % (actor.name, healed))
        self._end_player_turn()

    def _try_flee(self):
        actor = self.get_actor()
        if self.combat_service.try_flee(actor.speed, self.enemy.speed):
            self.phase = "fled"
            self._add_log("Escapas de la batalla.")
            return
        self._add_log("No pudiste huir.")
        self._end_player_turn()

    def _end_player_turn(self):
        self.actor_index += 1
        if not self.enemy.is_alive():
            self._win()
            return
        self._set_menu()
        self._enemy_turn()

    def _enemy_turn(self):
        target = self.combat_service.choose_target(self.game.state.party)
        if target is None:
            self.phase = "defeat"
            return
        damage = self.combat_service.attack(self.enemy, target)
        self._add_log("%s hace %d de dano a %s." % (self.enemy.name, damage, target.name))
        if self.combat_service.is_defeat(self.game.state.party):
            self.phase = "defeat"
            self._add_log("El equipo ha caido.")

    def _win(self):
        party = self.game.state.party
        exp = self.enemy.exp_reward
        berries = self.enemy.berry_reward
        self.progression_service.distribute_exp(party, exp)
        self.inventory_service.add_berries(self.game.state, berries)
        self.phase = "victory"
        self._add_log("Ganas %d de EXP y %d berries." % (exp, berries))

    def _leave(self):
        if self.phase == "defeat":
            for member in self.game.state.party:
                member.full_restore()
            self.game.change_scene("world")
            return
        if self.phase == "victory" and self.after_scene:
            self.game.change_scene("dialog", scene_id=self.after_scene)
            return
        self.game.change_scene("world")
