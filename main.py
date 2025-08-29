import pygame
from constants import *
from player import Player


def main():
    pygame.init
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    dt = 0
    clock = pygame.time.Clock()

    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updateable, drawable)

    player = Player(x = SCREEN_WIDTH/2, y =  SCREEN_HEIGHT/2)

    while 1:
        screen.fill("black")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60)/1000
        
        for item in drawable:
            item.draw(screen)

        updateable.update(dt)


        
        pygame.display.flip()


if __name__ == "__main__":
    main()
