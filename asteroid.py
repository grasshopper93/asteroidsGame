import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
        )

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        # always kill the current asteroid
        self.kill()

        # small asteroid, we are done
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # big or medium asteroid one, split
        log_event("asteroid_split")

        # determine the random angle for the split
        random_angle = random.uniform(20, 50)

        # create two new direction vectors
        vector1 = self.velocity.rotate(random_angle)
        vector2 = self.velocity.rotate(-random_angle)

        # calculate new radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # create the two new "baby" asteroids at the current position
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        # assign velocities (scaled up by 1.2 to make them faster)
        asteroid1.velocity = vector1 * 1.2
        asteroid2.velocity = vector2 * 1.2
