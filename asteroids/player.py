import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)  # Call parent class constructor
        self.rotation = 0  # Initialize rotation to 0
        self.shoot_timer = 0.0  # Initialize shoot timer to 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)  # Draw the triangle

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt  # Add PLAYER_TURN_SPEED * dt to the player's current rotation

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt  # Move the player in the direction of rotation

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)  # Rotate left when 'a' is pressed
        if keys[pygame.K_d]:
            self.rotate(dt)  # Rotate right when 'd' is pressed
        if keys[pygame.K_w]:
            self.move(dt)  # Move forward when 'w' is pressed
        if keys[pygame.K_s]:
            self.move(-dt)  # Move backward when 's' pressed
        if keys[pygame.K_SPACE]:
            if self.shoot_timer <= 0:  # Only shoot if the timer is not active
                self.shoot()
                self.shoot_timer = PLAYER_SHOOT_COOLDOWN  # Reset the timer

        # Decrease the shoot timer
        if self.shoot_timer > 0:
            self.shoot_timer -= dt

    def shoot(self):
        # Create a new shot at the player's position
        shot = Shot(self.position.x, self.position.y)
        # Set the shot's velocity based on the player's rotation
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = forward * PLAYER_SHOOT_SPEED
