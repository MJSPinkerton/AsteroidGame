from circleshape import CircleShape
from constants import *
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position,self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        split_angle = random.uniform(20,50)
        first_asteroid_velocity = self.velocity.rotate(split_angle)
        second_asteroid_velocity = self.velocity.rotate(-split_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        first_child = Asteroid(self.position.x,self.position.y,new_radius)
        second_child = Asteroid(self.position.x,self.position.y,new_radius)
        first_child.velocity = first_asteroid_velocity * 1.2
        second_child.velocity = second_asteroid_velocity * 1.2
