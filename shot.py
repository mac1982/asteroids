import pygame
import circleshape
from constants import SHOT_RADIUS
class Shot(cirsleshape.CircleShape):
    def __init __(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)