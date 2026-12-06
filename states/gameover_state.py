import pygame
import sys
from utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK, RED, GREEN
class GameOverState:
    def __init__(self, switch_state_callback, params=None):
        self.switch_state = switch_state_callback
        self.winner = params.get("winner", "Player") if params else "Player"
        pygame.font.init()
        self.title_font = pygame.font.Font("assets/fonts/MyFont.ttf", 64)
        self.text_font = pygame.font.Font("assets/fonts/MyFont.ttf", 32)
        self.button_font = pygame.font.Font("assets/fonts/MyFont.ttf", 24)
        self.play_again_button = pygame.Rect(SCREEN_WIDTH // 2 - 150, 350, 300, 50)
        self.menu_button = pygame.Rect(SCREEN_WIDTH // 2 - 150, 420, 300, 50)
        self.quitbut = pygame.Rect(SCREEN_WIDTH // 2 - 150, 490, 300, 50)
        try:
            self.bg = pygame.image.load("assets/images/background.png")
            self.bg = pygame.transform.scale(self.bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
        except:
            self.bg = None
    def handleevent(self, event):
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse = pygame.mouse.get_pos()
            if self.play_again_button.collidepoint(mouse):
                self.switch_state(1)
            elif self.menu_button.collidepoint(mouse):
                self.switch_state(0)
            elif self.quitbut.collidepoint(mouse):
                pygame.quit()
                sys.exit()
    def update(self):
        pass
    def render(self, screen):
        if self.bg:
            screen.blit(self.bg, (0, 0))
        else:
            screen.fill(WHITE)
        title_text = self.title_font.render("Game Over!", True, BLACK)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        screen.blit(title_text, title_rect)
        winner_text = self.text_font.render(f"{self.winner} wins!", True, BLACK)
        winner_rect = winner_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        screen.blit(winner_text, winner_rect)
        pygame.draw.rect(screen, GREEN, self.play_again_button, border_radius=5)
        play_text = self.button_font.render("Play Again", True, BLACK)
        play_text_rect = play_text.get_rect(center=self.play_again_button.center)
        screen.blit(play_text, play_text_rect)
        pygame.draw.rect(screen, (0, 0, 255), self.menu_button, border_radius=5)
        menu_text = self.button_font.render("Main Menu", True, BLACK)
        menu_text_rect = menu_text.get_rect(center=self.menu_button.center)
        screen.blit(menu_text, menu_text_rect)
        pygame.draw.rect(screen, RED, self.quitbut, border_radius=5)
        quit_text = self.button_font.render("Quit", True, BLACK)
        quit_text_rect = quit_text.get_rect(center=self.quitbut.center)
        screen.blit(quit_text, quit_text_rect)