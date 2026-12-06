import pygame
import math
from utils.constants import GRAVITY,RED_DAMAGE,CHUCK_DAMAGE,BLUE_DAMAGE,BOMB_DAMAGE
class Bird(pygame.sprite.Sprite):
    def __init__(self, birdtype, x, y):
        super().__init__()
        self.type = birdtype
        if birdtype == "RED":
            self.image = pygame.image.load("assets/images/red.png").convert_alpha()
            self.damage = RED_DAMAGE
        elif birdtype == "CHUCK":
            self.image = pygame.image.load("assets/images/chuck.png").convert_alpha()
            self.damage = CHUCK_DAMAGE
        elif birdtype == "BLUE":
            self.image = pygame.image.load("assets/images/blue.png").convert_alpha()
            self.damage = BLUE_DAMAGE
        elif birdtype == "BOMB":
            self.image = pygame.image.load("assets/images/bomb.png").convert_alpha()
            self.damage = BOMB_DAMAGE
        else:
            raise ValueError(f"Unknown bird type: {birdtype}")
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.position = pygame.math.Vector2(x, y)
        self.velocity = pygame.math.Vector2(0, 0)
        self.launched = False
        self.stopped = False
        self.radius = 20        
    def launch(self, angle, power):
        self.launched = True
        angle = math.radians(angle)
        self.velocity.x = math.cos(angle) * power
        self.velocity.y = -math.sin(angle) * power  
    def update(self):
        if not self.launched or self.stopped:
            return
        self.velocity.y += GRAVITY
        self.position += self.velocity
        self.rect.center = (int(self.position.x), int(self.position.y))
        if (self.position.x < -50 or self.position.x > +1490 or 
            self.position.y > 950):
            self.kill()
    def get_damage(self, block_type):
        return self.damage.get(block_type, 0)  
    def stop(self):
        self.stopped = True
        self.velocity = pygame.math.Vector2(0, 0)