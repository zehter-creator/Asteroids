import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    containers = ()
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split"),
            uni = random.uniform(20,50)
            first_asto_rotation = self.velocity.rotate(uni)
            second_asto_rotation = self.velocity.rotate(-uni)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            second_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            first_asteroid.velocity = first_asto_rotation * 1.2
            second_asteroid.velocity = second_asto_rotation * 1.2


    def draw(self, screen):
        pygame.draw.circle(screen,"white", self.position ,self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt