import pygame
import sys
from constants import SCREEN_HEIGHT , SCREEN_WIDTH
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot
from logger import log_state, log_event

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers= (asteroids, updatable, drawable)
    AsteroidField.containers= (updatable)
    Shot.containers = (shots, updatable, drawable)
    player = Player(x= SCREEN_WIDTH / 2, y= SCREEN_HEIGHT /2)
    field = AsteroidField()
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        screen.fill("black")

        for draws in drawable:
            draws.draw(screen)
        
        for astroid in asteroids:
            if CircleShape.collides_with(astroid, player) == True:
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:    
                if CircleShape.collides_with(astroid, shot) == True:
                    log_event("asteroid_shot")
                    astroid.split()
    
        dt = clock.tick(60) / 1000.0
        
        pygame.display.flip()
    print(f"Starting Asteroids\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
