from logger import log_event
import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            x = random.uniform(20,50)
            new_velo = self.velocity.rotate(x)
            new_velo_neg = self.velocity.rotate(-x)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            pos = self.position
            x = pos.x
            y = pos.y
            asteroid1 = Asteroid(x,y,new_radius)
            asteroid1.velocity = new_velo * 1.2
            asteroid2 = Asteroid(x,y,new_radius)
            asteroid2.velocity = new_velo_neg * 1.2

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(
                    screen,
                    "white",
                    self.position,
                    self.radius,
                    LINE_WIDTH
                )
    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)
