from constants import *
import pygame
import sys




#Game loop
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock =pygame.time.Clock()
    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
    
    screen.fill((0, 0, 0))
    pygame.display.flip()
    
    dt = pygame.time.Clock().tick(60) / 1000


if __name__ == "__main__":
    main()
