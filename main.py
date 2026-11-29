import ast
import sys
import pygame
from shot import Shots
from player import Player
from logger import log_state
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from astroids import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from circleshape import CircleShape
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2
    Shots.containers = (shots, updatable, drawable)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()
    my_player = Player(x,y)
    shotss = shots
    clock =  pygame.time.Clock()
    dt = 0.0
    while True:
            log_state()
            updatable.update(dt)
            screen.fill("black")
            for sprite in drawable:
                sprite.draw(screen)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
            for astroid in asteroids:
                for shot in shotss:
                    if astroid.collides_with(shot):
                        log_event("asteroid_shot")
                        astroid.split()
                        shot.kill()
            for astroid in asteroids:
                if astroid.collides_with(my_player) == True:
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()


            dt = clock.tick(60) /1000

            pygame.display.flip()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print("Screen width: 1280")
    print("Screen height: 720")


if __name__ == "__main__":
    main()
