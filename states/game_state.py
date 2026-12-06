import pygame
import random
import math
import sys
from utils.constants import (SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK, SKY_BLUE, 
                           PLAYER1_POSITION, PLAYER2_POSITION, BIRD_GENERATION,GRAVITY)
from sprites.bird import Bird
from sprites.block import Block
from sprites.catapult import Catapult
class gamestate:
    def __init__(self, switch_state_callback, params=None):
        self.switch_state = switch_state_callback
        self.player1_name = params.get("player1_name", "Player 1") if params else "Player 1"
        self.player2_name = params.get("player2_name", "Player 2") if params else "Player 2"
        pygame.font.init()
        self.game_font = pygame.font.Font("assets/fonts/MyFont.ttf", 24)
        self.title_font = pygame.font.Font("assets/fonts/MyFont.ttf", 32)    
        self.currentplayer =  random.choice([1,2])
        self.dragging = False
        self.game_over = False
        self.winner = None
        self.batch_size = 3 
        self.current_batch_index = 0
        self.all_sprites = pygame.sprite.Group()
        self.birds = pygame.sprite.Group()
        self.blocks1 = pygame.sprite.Group()  
        self.blocks2 = pygame.sprite.Group()
        self.catapult1 = Catapult(PLAYER1_POSITION[0], PLAYER1_POSITION[1], False)
        self.catapult2 = Catapult(PLAYER2_POSITION[0], PLAYER2_POSITION[1], True)
        self.all_sprites.add(self.catapult1, self.catapult2)
        self.makefortress(1)
        self.makefortress(2)
        self.current_bird = None
        self.player1_birds = []
        self.player2_birds = []
        self.generatebirds()
        self.background = pygame.image.load("assets/images/background.png")
        self.background = pygame.transform.scale(self.background, (SCREEN_WIDTH, SCREEN_HEIGHT))    
    def makefortress(self, player_num):
        block_types = ["wood", "ice", "stone"]
        if player_num == 1:     
            base_x = 50
            base_y = SCREEN_HEIGHT - 350
        else:       
            base_x = SCREEN_WIDTH - 200
            base_y = SCREEN_HEIGHT - 350
        for col in range(3):
            for row in range(4):
                block_type = random.choice(block_types)
                x = base_x + col * 50
                y = base_y + row * 50
                block = Block(block_type, x, y)
                self.all_sprites.add(block)
                if player_num == 1:
                    self.blocks1.add(block)
                else:
                    self.blocks2.add(block)
    def generatebirds(self):
        birdtypes = ["RED", "CHUCK", "BLUE", "BOMB"]
        self.player1_birds = birdtypes.copy()
        self.player2_birds = birdtypes.copy()
        random.shuffle(self.player1_birds)  
        random.shuffle(self.player2_birds)  
    def newbird(self, player_num):
        birdtypes = ["RED", "CHUCK", "BLUE", "BOMB"]
        
        if player_num == 1 and not self.player1_birds:
            self.player1_birds = birdtypes.copy()
            random.shuffle(self.player1_birds) 
        elif player_num == 2 and not self.player2_birds:
            self.player2_birds = birdtypes.copy()
            random.shuffle(self.player2_birds)
    def prepbird(self):
        if self.currentplayer == 1:
            if not self.player1_birds:
                self.newbird(1)
            birdtype = self.player1_birds.pop(0)
            slingpoint = self.catapult1.get_slingpoint()
            self.current_bird = Bird(birdtype, slingpoint[0], slingpoint[1])
        else:
            if not self.player2_birds:
                self.newbird(2)
            birdtype = self.player2_birds.pop(0)
            slingpoint = self.catapult2.get_slingpoint()
            self.current_bird = Bird(birdtype, slingpoint[0], slingpoint[1])
        self.all_sprites.add(self.current_bird)
        self.birds.add(self.current_bird)
    def handleevent(self, event):
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.switch_state(0)
        if not self.game_over:
            if not self.current_bird:
                self.prepbird()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                if (self.current_bird and not self.current_bird.launched and
                    pygame.math.Vector2(mouse[0] - self.current_bird.rect.centerx,
                                        mouse[1] - self.current_bird.rect.centery).length() < 50):
                    self.dragging = True
                    if self.currentplayer == 1:
                        self.catapult1.start_drag(mouse)
                    else:
                        self.catapult2.start_drag(mouse)
            elif event.type == pygame.MOUSEMOTION:
                if self.dragging:
                    mouse = pygame.mouse.get_pos()
                    if self.currentplayer == 1:
                        self.catapult1.update_drag(mouse)
                    else:
                        self.catapult2.update_drag(mouse)
                    if self.currentplayer == 1:
                        drag_pos = self.catapult1.drag_current
                    else:
                        drag_pos = self.catapult2.drag_current
                    if drag_pos:
                        self.current_bird.rect.center = drag_pos
                        self.current_bird.position = pygame.math.Vector2(drag_pos)
            elif event.type == pygame.MOUSEBUTTONUP:
                if self.dragging:
                    mouse = pygame.mouse.get_pos()
                    if self.currentplayer == 1:
                        angle, power = self.catapult1.end_drag()
                    else:
                        angle, power = self.catapult2.end_drag()     
                    if angle is not None and power is not None:
                        self.current_bird.launch(angle, power)     
                    self.dragging = False
    def _check_collisions(self):
        if not self.current_bird or not self.current_bird.launched:
            return
        target_blocks = self.blocks2 if self.currentplayer == 1 else self.blocks1
        collided_blocks = pygame.sprite.spritecollide(self.current_bird, target_blocks, False)
        if collided_blocks:
            for block in collided_blocks:
                damage = self.current_bird.get_damage(block.block_type)
                destroyed = block.take_damage(damage)
                if destroyed:
                    block.kill()
            self.current_bird.stop()
            self.turn_delay = 30 
    def checkgameend(self):
        if len(self.blocks1) == 0:
            self.game_over = True
            self.winner = self.player2_name
        elif len(self.blocks2) == 0:
            self.game_over = True
            self.winner = self.player1_name
    def switchplayer(self):
        self.currentplayer = 2 if self.currentplayer == 1 else 1
        self.current_bird = None
    def update(self):
        self.all_sprites.update()
        self._check_collisions()
        self.checkgameend()
        if self.game_over:
            self.turn_delay = self.turn_delay - 1 if hasattr(self, 'turn_delay') else 60
            if self.turn_delay <= 0:
                self.switch_state(2, {"winner": self.winner})
                return
        if (self.current_bird and self.current_bird.launched and 
            (self.current_bird.stopped or 
             self.current_bird.rect.x < -50 or 
             self.current_bird.rect.x > SCREEN_WIDTH + 50 or
             self.current_bird.rect.y > SCREEN_HEIGHT + 50)):
            if self.current_bird.stopped:
                self.current_bird.kill()
            self.switchplayer()
            self.turn_delay = 30
    
    def draw_trajectory_arc(self, screen, start_pos, end_pos):
        if not start_pos or not end_pos:
            return
        dx = start_pos[0] - end_pos[0]
        dy = start_pos[1] - end_pos[1]
        angle = math.atan2(dy, dx) 
        power = math.hypot(dx, dy)//4
        velocity = power  
        vx = velocity * math.cos(angle)
        vy = velocity * math.sin(angle)  
        x0, y0 = start_pos
        for t in range(1, 30):
            dt = t 
            x = x0 + vx * dt
            y = y0 + vy * dt + 0.5 * GRAVITY * dt ** 2
            pygame.draw.circle(screen, (255, 255, 255), (int(x), int(y)), 3)
    def render(self, screen):
        if self.background:
            screen.blit(self.background, (0, 0))
        else:
            screen.fill(SKY_BLUE)
            pygame.draw.rect(screen, (139, 69, 19), 
                            pygame.Rect(0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100))
        if self.dragging:
            if self.currentplayer == 1:
                self.catapult1.draw_trajectory(screen)
                if self.catapult1.drag_start and self.catapult1.drag_current:
                    self.draw_trajectory_arc(screen, self.catapult1.drag_start, self.catapult1.drag_current)
            else:
                self.catapult2.draw_trajectory(screen)
                if self.catapult2.drag_start and self.catapult2.drag_current:
                    self.draw_trajectory_arc(screen, self.catapult2.drag_start, self.catapult2.drag_current)
        self.all_sprites.draw(screen)
        p1_text = self.game_font.render(f"{self.player1_name}", True, BLACK)
        screen.blit(p1_text, (20, 20))
        p2_text = self.game_font.render(f"{self.player2_name}", True, BLACK)
        p2_rect = p2_text.get_rect()
        screen.blit(p2_text, (SCREEN_WIDTH - p2_rect.width - 20, 20))
        turn_text = self.title_font.render(f"{self.player1_name if self.currentplayer == 1 else self.player2_name}'s Turn", True, BLACK)
        turn_rect = turn_text.get_rect(center=(SCREEN_WIDTH // 2, 30))
        screen.blit(turn_text, turn_rect)
        if self.game_over:
            over_text = self.title_font.render(f"Game Over! {self.winner} wins!", True, BLACK)
            over_rect = over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            bg_rect = over_rect.copy()
            bg_rect.inflate_ip(20, 20)
            pygame.draw.rect(screen, WHITE, bg_rect)
            pygame.draw.rect(screen, BLACK, bg_rect, 2)
            screen.blit(over_text, over_rect)