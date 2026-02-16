import sys
import pygame
from settings import Settings as st
from ship import Ship
def run_game():
    pygame.init()
    #initialize game and create a screen object
    game_settings=st()
    screen=pygame.display.set_mode((game_settings.sc_width, game_settings.sc_height))
    # sc=pygame.display.set_mode((1200, 1200))
    pygame.display.set_caption("Invadors")

    #ser background color.abs
    # bgl=(230,230,255)
    bgl=game_settings.bgl

    #make a ship
    ship=Ship(screen)

    #start the main loop
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                sys.exit()
        # sc.fill(bgl)
        screen.fill(bgl)
        ship.blitme()   

        pygame.display.flip()

run_game()