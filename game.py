import pygame
from utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT, STATE_MENU, STATE_GAME, STATE_GAMEOVER
from states.menu_state import menu
from states.game_state import gamestate
from states.gameover_state import GameOverState
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Angry Birds - 2 Player")
        self.clock = pygame.time.Clock()
        self.current_state_id = STATE_MENU
        self.states = {}
        self.state_params = {}
        self.states[STATE_MENU] = menu(self.switch_state)
        self.states[STATE_GAME] = gamestate(self.switch_state)
        self.states[STATE_GAMEOVER] = GameOverState(self.switch_state)
        self.current_state = self.states[self.current_state_id]
    def switch_state(self, state_id, params=None):
        self.current_state_id = state_id
        self.state_params = params if params else {}
        if state_id == STATE_MENU:
            self.states[STATE_MENU] = menu(self.switch_state)
        elif state_id == STATE_GAME:
            self.states[STATE_GAME] = gamestate(self.switch_state, self.state_params)
        elif state_id == STATE_GAMEOVER:
            self.states[STATE_GAMEOVER] = GameOverState(self.switch_state, self.state_params)
        self.current_state = self.states[self.current_state_id]
    def event(self):
        for event in pygame.event.get():
            self.current_state.handleevent(event)
    def update(self):
        self.current_state.update()
    def render(self):
        self.current_state.render(self.screen)
        pygame.display.flip()
    def run(self):
        running = True
        while running:
            self.event()
            self.update()
            self.render()
            self.clock.tick(60)  