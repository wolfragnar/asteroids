import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

from sys import exit
from logger import log_event

from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT

from logger import log_state

def main():
    pygame.init()

    # add groups
    asteroids = pygame.sprite.Group()   
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # add classes to groups
    Asteroid.containers = (asteroids, drawable, updatable)
    AsteroidField.containers = (updatable,)
    Player.containers = (drawable, updatable)
    Shot.containers = (shots, drawable, updatable)

    # create objects
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    clock = pygame.time.Clock()
    # create dt
    dt = 0

    # debug print
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    while True:
        # 60 fps / update time elapsed since last frame
        dt = clock.tick(60) / 1000

        log_state()
        # exit game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # screen background / refresh for new frame draw
        screen.fill("black")

        # update things
        updatable.update(dt)

        # check for collisions
        for asteroid in asteroids:
            # player/asteroid -> game over
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                exit()
            # shot/asteroid -> destroy asteroid
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.kill()
                    shot.kill()

        # draw things
        for thing in drawable:
            thing.draw(screen)

        # update display
        pygame.display.flip()


if __name__ == "__main__":
    main()
