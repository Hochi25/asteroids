import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player, CircleShape


        



def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
  

    t = pygame.time.Clock()
    dt = 0
    i = True
    while i is True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        t.tick(60)
        dt = t.tick(60) / 1000
        print(dt)
        screen.fill("black")
        for things in drawable:
            things.draw(screen)
        updatable.update(dt)
        pygame.display.flip()

if __name__ == "__main__":
    main()
