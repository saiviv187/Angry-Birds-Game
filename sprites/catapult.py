import pygame
import math
from utils.constants import MAX_POWER,GRAVITY
class Catapult(pygame.sprite.Sprite):
    def __init__(self, x, y,is_flipped=False):
        super().__init__()
        self.base_image = pygame.image.load("assets/images/sling.png").convert_alpha()
        self.base_image = pygame.transform.scale(self.base_image, (75,135))
        if is_flipped:
            self.base_image = pygame.transform.flip(self.base_image, True, False)
        self.image = self.base_image
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.position = (x, y)
        self.is_flipped = is_flipped
        self.slingpoint = (x, y - 40)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.drag_start = None
        self.drag_current = None
    def start_drag(self, pos):
        self.drag_start = self.slingpoint
        self.drag_current = pos
    def update_drag(self, pos):
        self.drag_current = pos
        dx = pos[0] - self.slingpoint[0]
        dy = pos[1] - self.slingpoint[1]
        distance = math.sqrt(dx**2 + dy**2)
        MAX_DRAG_DISTANCE = 100  
        if distance > MAX_DRAG_DISTANCE:
            angle = math.atan2(dy, dx)
            dx = math.cos(angle) * MAX_DRAG_DISTANCE
            dy = math.sin(angle) * MAX_DRAG_DISTANCE
        self.drag_current = (self.slingpoint[0] + dx, self.slingpoint[1] + dy)
    def end_drag(self):
        if not self.drag_start and not self.drag_current:
            return None,None
        dx = self.drag_start[0] - self.drag_current[0]
        dy = self.drag_start[1] - self.drag_current[1]
        if(self.is_flipped):
            dx = -dx
        dist= min(math.sqrt(dx**2 + dy**2),MAX_POWER*15)
        power=(dist//4)
        if(dx==0):
            angle=90 if dy>0 else 270
        else:
            angle = math.degrees(math.atan(dy / dx))
            if dx < 0:
                angle = 180 - angle
            elif dy < 0:
                angle = 360 -angle
        self.drag_start = None
        self.drag_current = None
        if(self.is_flipped):
            angle = 180 - angle
        return angle, power
    def draw_trajectory(self, screen):
        if self.drag_start and self.drag_current:
            pygame.draw.line(screen, (255, 255, 255), self.drag_start, self.drag_current, 5)
            pygame.draw.circle(screen, (255, 0, 0), (int(self.drag_current[0]), int(self.drag_current[1])), 5)

    def get_slingpoint(self):
        return self.slingpoint

