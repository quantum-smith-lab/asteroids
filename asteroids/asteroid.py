import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        # Initialize velocity (you might want to set this randomly)
        self.velocity = pygame.Vector2(0, 0)  # Should be set when creating the asteroid

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (int(self.position.x), int(self.position.y)), self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        """Split the asteroid into smaller pieces if it's large enough."""
        self.kill()  # Kill the current asteroid

        if self.radius <= ASTEROID_MIN_RADIUS:
            return  # No need to split small asteroids

        # Generate a random angle for splitting
        random_angle = random.uniform(20, 50)

        # Create two new velocity vectors by rotating the original velocity
        vel1 = self.velocity.rotate(random_angle)
        vel2 = self.velocity.rotate(-random_angle)

        # Compute the new radius for the smaller asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Create two new asteroids at the current position with the new radius
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        # Set the velocities for the new asteroids
        asteroid1.velocity = vel1 * 1.2  # Move faster
        asteroid2.velocity = vel2 * 1.2  # Move faster

    # Static containers field
    containers = None
