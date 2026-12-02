from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
import circleshape
from logger import log_event
from random import uniform
import asteroidfield


class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
        self.radius = radius
    
    def draw(self, screen):
        pygame.draw.circle(surface=screen, color="white", center=self.position, radius=self.radius, width=LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        

    def split(self):
        
        random_angle= uniform(20, 50)
        asteroid1_angle = self.velocity.rotate(random_angle)
        asteroid2_angle = self.velocity.rotate(random_angle * -1)
        self.kill()
        log_event("asteroid_split")
        if self.radius <= ASTEROID_MIN_RADIUS:
            return        
        self.radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1_split = Asteroid(self.position.x, self.position.y, self.radius)
        asteroid1_split.velocity = asteroid1_angle * 1.2
        asteroid2_split = Asteroid(self.position.x, self.position.y, self.radius)
        asteroid2_split.velocity = asteroid2_angle * 1.2
        

        
        
        pass
