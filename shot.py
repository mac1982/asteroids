import pygame
import circleshape
from constants import SHOT_RADIUS, LINE_WIDTH, PLAYER_SHOOT_SPEED

class Shot(circleshape.CircleShape):
    
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.x = x
        self.y = y
        # self.radius = SHOT_RADIUS
    
    def draw(self, screen:pygame.Surface):
        pygame.draw.circle(screen, "red", self.position, SHOT_RADIUS, LINE_WIDTH)

    def update(self, dt: float):
        self.position += self.velocity * PLAYER_SHOOT_SPEED * dt
    