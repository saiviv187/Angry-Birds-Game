import pygame
from utils.constants import WOOD_HEALTH,ICE_HEALTH,STONE_HEALTH
class Block(pygame.sprite.Sprite):
    def __init__(self, block_type, x, y):
        super().__init__()
        self.block_type = block_type
        if block_type == "wood":
            self.max_health = WOOD_HEALTH
            self.image = pygame.image.load("assets/images/wood1.png").convert_alpha()
        elif block_type == "ice":
            self.max_health = ICE_HEALTH
            self.image = pygame.image.load("assets/images/ice1.png").convert_alpha()
        elif block_type == "stone":
            self.max_health = STONE_HEALTH
            self.image = pygame.image.load("assets/images/stone1.png").convert_alpha()     
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)       
        self.health = self.max_health   
    def take_damage(self, damage):
        self.health -= damage
        health_ratio = self.health / self.max_health
        if(health_ratio <= 0):
            return True
        elif(health_ratio <= 0.6):
            if self.block_type == "wood":
                self.image = pygame.image.load("assets/images/wood2.png").convert_alpha()
            elif self.block_type == "ice":
                self.image = pygame.image.load("assets/images/ice2.png").convert_alpha()
            elif self.block_type == "stone":
                self.image = pygame.image.load("assets/images/stone2.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (50, 50))
        elif(health_ratio <= 0.3):
            if self.block_type == "wood":
                self.image = pygame.image.load("assets/images/wood3.png").convert_alpha()
            elif self.block_type == "ice":
                self.image = pygame.image.load("assets/images/ice3.png").convert_alpha()
            elif self.block_type == "stone":
                self.image = pygame.image.load("assets/images/stone3.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (50, 50))
            
           