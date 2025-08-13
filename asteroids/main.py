from constants import SCREEN_WIDTH, SCREEN_HEIGHT
import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from shot import Shot

def main():
    pygame.init()

    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Create sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Set up container groups for each class
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)

    # Create game objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    # Initialize running variable
    running = True

    # Main game loop
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Game logic
        screen.fill("black")
        dt = clock.tick(60) / 1000.0

        # Update all updatable objects
        updatable.update(dt)

        # Check for collisions
        for asteroid in asteroids:
            if player.collision(asteroid):
                print("Game over!")
                running = False
                break

            # Check for collisions between shots and asteroids
            for shot in shots:
                if shot.collision(asteroid):
                    # Remove the asteroid and shot on collision
                    asteroid.split()  # Split the asteroid
                    shot.kill()  # Remove the shot
                    break

        # Rendering
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
