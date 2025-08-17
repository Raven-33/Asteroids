import pygame
from constants import *
from circleshape import *
from player import *
from asteroid import *
from asteroidfield import *
import sys

def main():
    pygame.init
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    dt = 0

    bullets = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (bullets, drawable, updatable)

    # Create Player Object
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    # Create Asteroid Field

    asteroid_field = AsteroidField()


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collision(player):
                print("Game Over!")
                sys.exit()
            for bullet in bullets:
                if asteroid.collision(bullet):
                    bullet.kill()
                    asteroid.split()
                
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
       
    

   # print("Starting Asteroids!")
   # #print(f"Screen width: {SCREEN_WIDTH}")
   # #print(f"Screen height: {SCREEN_HEIGHT}")gi



if __name__ == "__main__":
    main()
