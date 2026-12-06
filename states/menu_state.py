import pygame
import sys
from utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK, RED, GREEN,SKY_BLUE

class menu:
    def __init__(self, switch_state_callback):
        self.switch_state = switch_state_callback
        self.title_font = pygame.font.Font("assets/fonts/MyFont.ttf", 64)
        self.button_font = pygame.font.Font("assets/fonts/MyFont.ttf", 32)
        self.input_font = pygame.font.Font("assets/fonts/MyFont.ttf", 24)
        self.player1_name = "Player 1"
        self.player2_name = "Player 2"
        self.activefield = None
        self.startbut = pygame.Rect(SCREEN_WIDTH//2 - 100, 400, 200, 50)
        self.quitbut = pygame.Rect(SCREEN_WIDTH//2 - 100, 470, 200, 50)
        self.p1input = pygame.Rect(SCREEN_WIDTH // 2 - 150, 280, 300, 40)
        self.p2_input_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, 340, 300, 40)
        self.bg = None
        self.bg = pygame.image.load("assets/images/angry.jpg").convert_alpha()
        self.bg = pygame.transform.scale(self.bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.rules_screen = True
        self.rules_display_time = pygame.time.get_ticks() 
    def handleevent(self, event):
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse = pygame.mouse.get_pos()
            if self.p1input.collidepoint(mouse):
                self.activefield = "player1"
            elif self.p2_input_rect.collidepoint(mouse):
                self.activefield = "player2"
            else:
                self.activefield = None
            if self.startbut.collidepoint(mouse):
                self.switch_state(1, {"player1_name": self.player1_name, "player2_name": self.player2_name})
            elif self.quitbut.collidepoint(mouse):
                pygame.quit(); sys.exit()
        elif event.type == pygame.KEYDOWN and self.activefield:
            if event.key == pygame.K_BACKSPACE:
                if self.activefield == "player1":
                    self.player1_name = self.player1_name[:-1]
                elif self.activefield == "player2":
                    self.player2_name = self.player2_name[:-1]
            elif len(self.player1_name) < 15 or self.activefield == "player2":
                if self.activefield == "player1":
                    self.player1_name += event.unicode
                elif self.activefield == "player2":
                    self.player2_name += event.unicode
    def update(self):
        pass
    def render(self, screen):
        if self.rules_screen:
            self.renderrules(screen)
        else:
            self.rendermenu(screen)
    def rendermenu(self, screen):
        screen.blit(self.bg, (0, 0))
        title_surface = self.title_font.render("Angry Birds 2 Player", True, BLACK)
        screen.blit(title_surface, title_surface.get_rect(center=(SCREEN_WIDTH//2, 100)))
        screen.blit(self.input_font.render("Player 1 Name:", True, BLACK), (self.p1input.x, self.p1input.y - 20))
        screen.blit(self.input_font.render("Player 2 Name:", True, BLACK), (self.p2_input_rect.x, self.p2_input_rect.y - 20))
        pygame.draw.rect(screen, RED if self.activefield == "player1" else BLACK, self.p1input, 2)
        pygame.draw.rect(screen, RED if self.activefield == "player2" else BLACK, self.p2_input_rect, 2)
        screen.blit(self.input_font.render(self.player1_name, True, BLACK), (self.p1input.x + 10, self.p1input.y + 8))
        screen.blit(self.input_font.render(self.player2_name, True, BLACK), (self.p2_input_rect.x + 10, self.p2_input_rect.y + 8))
        self.renderbut(screen, self.startbut, "Start Game", GREEN)
        self.renderbut(screen, self.quitbut, "Quit", RED)
    def renderrules(self, screen):
        screen.fill(SKY_BLUE)  
        rules_title = self.title_font.render("Game Rules", True, BLACK)
        screen.blit(rules_title, rules_title.get_rect(center=(SCREEN_WIDTH//2, 50)))
        rules_text = [
            "1. Use the mouse to aim the sling and shoot the blocks",
            "2. Each bird is has different damage on different blocks.",
            "3. The game ends when all blocks of your opponent are destroyed.",
            "4. Have fun!"
        ]
        rule_y = 150
        for rule in rules_text:
            rule_surface = self.input_font.render(rule, True, BLACK)
            screen.blit(rule_surface, (SCREEN_WIDTH // 2 - 150, rule_y))
            rule_y += 40
        back_button = pygame.Rect(SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT - 150, 200, 50)
        self.renderbut(screen, back_button, "Back to Menu", (255, 165, 0))
        mouse = pygame.mouse.get_pos()
        if back_button.collidepoint(mouse):
            if pygame.mouse.get_pressed()[0]:
                self.rules_screen = False 
        current_time = pygame.time.get_ticks()
        if current_time - self.rules_display_time > 5000:  
            self.rules_screen = False  
    def renderbut(self, screen, rect, text, color):
        mouse = pygame.mouse.get_pos()
        if rect.collidepoint(mouse):
            color = (min(color[0] + 20, 255), min(color[1] + 20, 255), min(color[2] + 20, 255)) 
        pygame.draw.rect(screen, color, rect, border_radius=15)
        pygame.draw.rect(screen, BLACK, rect, 3, border_radius=15)  
        label = self.button_font.render(text, True, BLACK)
        screen.blit(label, label.get_rect(center=rect.center))
