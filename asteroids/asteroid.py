from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            angle = random.uniform(20, 50)
            left_asteroid_speed = self.velocity.rotate(angle)
            right_asteroid_speed = self.velocity.rotate(-angle)
            self.radius -= ASTEROID_MIN_RADIUS
            left_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
            left_asteroid.velocity = left_asteroid_speed * 1.2
            right_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
            right_asteroid.velocity = right_asteroid_speed * 1.2
